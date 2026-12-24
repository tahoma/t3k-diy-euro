import { convertNamToNamb, PEDAL_WEIGHT_COUNT, resolveSlimmableContainer } from '../lib/namb.ts';
import { processIr } from '../lib/bank.ts';
import { inspectModel } from './format.ts';

function check(ok: unknown, message: string): asserts ok {
  if (!ok) throw new Error(message);
}

// Check JSON features the binary writer would otherwise coerce, then run the
// same binary checks used when reading captures from existing Rack banks.
export function parseModel(bytes: Uint8Array): Uint8Array {
  if (bytes.length >= 4 && new DataView(bytes.buffer, bytes.byteOffset, 4).getUint32(0, true) === 0x4e414d42) {
    return inspectModel(bytes);
  }
  let raw;
  try {
    raw = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
  } catch {
    throw new Error('Choose a .namb binary or a .nam JSON file.');
  }
  const m = raw?.architecture === 'SlimmableContainer' ? resolveSlimmableContainer(raw, 0) : raw;
  const layer = m?.config?.layers?.[0];
  check(
    m?.architecture === 'WaveNet' &&
      m.sample_rate === 48000 &&
      Array.isArray(m.config?.layers) &&
      m.config.layers.length === 1 &&
      !m.config.condition_dsp &&
      !m.config.head &&
      Array.isArray(m.weights) &&
      m.weights.length === PEDAL_WEIGHT_COUNT &&
      m.weights.every(Number.isFinite) &&
      Array.isArray(layer?.dilations) &&
      layer.dilations.length === 23 &&
      Array.isArray(layer.kernel_sizes) &&
      layer.kernel_sizes.length === 23,
    'This file is not a supported 48 kHz A2-Lite capture.',
  );
  const activations = Array.isArray(layer.activation) ? layer.activation : [layer.activation];
  check(
    (activations.length === 23 || !Array.isArray(layer.activation)) &&
      activations.every(
        (x: { type?: string; negative_slope?: number }) =>
          x?.type === 'LeakyReLU' &&
          (x.negative_slope === undefined || Math.fround(x.negative_slope) === Math.fround(0.01)),
      ),
    'Unsupported activation.',
  );
  const mode = layer.gating_mode;
  check(
    !layer.gated &&
      (!mode || mode === 'none' || (Array.isArray(mode) && mode.length === 23 && mode.every((x) => x === 'none'))),
    'Unsupported gating.',
  );
  return inspectModel(convertNamToNamb(m, 0).data);
}

// Bound memory before decoding. Only channel one enters the pedal IR pipeline.
export function readWave(bytes: Uint8Array): Float32Array {
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const u16 = (i: number) => view.getUint16(i, true);
  const u32 = (i: number) => view.getUint32(i, true);
  const tag = (i: number) => String.fromCharCode(...bytes.subarray(i, i + 4));
  check(
    bytes.length >= 44 && tag(0) === 'RIFF' && tag(8) === 'WAVE' && u32(4) === bytes.length - 8,
    'Expected a RIFF WAV file.',
  );
  let fmt = 0,
    source = 0,
    size = 0;
  for (let i = 12; i < bytes.length;) {
    check(i + 8 <= bytes.length, 'Truncated WAV chunk.');
    const len = u32(i + 4);
    check(i + 8 + len <= bytes.length, 'Truncated WAV chunk.');
    if (tag(i) === 'fmt ') {
      check(!fmt && len >= 16, 'Invalid WAV format block.');
      fmt = i + 8;
    }
    if (tag(i) === 'data') {
      check(!source, 'Multiple WAV streams.');
      source = i + 8;
      size = len;
    }
    i += 8 + len + (len % 2);
  }
  check(fmt && source && size && u32(fmt + 4) === 48000, 'Use a 48 kHz WAV cabinet impulse.');
  let kind = u16(fmt);
  if (kind === 65534) {
    const guidTail = [0, 0, 16, 0, 128, 0, 0, 170, 0, 56, 155, 113];
    check(
      u32(fmt - 4) >= 40 &&
        u16(fmt + 16) >= 22 &&
        u16(fmt + 18) === u16(fmt + 14) &&
        guidTail.every((x, i) => bytes[fmt + 28 + i] === x),
      'Unsupported extended WAV.',
    );
    kind = u32(fmt + 24);
  }
  const channels = u16(fmt + 2),
    step = u16(fmt + 12),
    bits = u16(fmt + 14);
  check(
    channels >= 1 &&
      channels <= 16 &&
      step === (channels * bits) / 8 &&
      size % step === 0 &&
      ((kind === 1 && [16, 24, 32].includes(bits)) || (kind === 3 && bits === 32)),
    'Use PCM 16/24/32 or float32 WAV.',
  );
  check(size / step <= 96000, 'Choose a cabinet impulse of two seconds or less.');
  const raw = new Float32Array(size / step);
  for (let i = 0; i < raw.length; i++) {
    const j = source + i * step;
    if (kind === 3) raw[i] = view.getFloat32(j, true);
    else if (bits === 16) raw[i] = view.getInt16(j, true) / 32768;
    else if (bits === 24) raw[i] = ((bytes[j] << 8) | (bytes[j + 1] << 16) | (bytes[j + 2] << 24)) / 2147483648;
    else raw[i] = view.getInt32(j, true) / 2147483648;
  }
  check(raw.every(Number.isFinite) && raw.some((x) => Math.abs(x) > 1e-30), 'Empty or nonfinite impulse.');
  const ir = processIr(raw, 48000);
  check(ir.every(Number.isFinite), 'Could not convert this impulse.');
  return ir;
}
