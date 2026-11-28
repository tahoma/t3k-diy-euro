#!/usr/bin/env python3
"""Check the proposed Seed3 resource contract against pinned sources; no hardware claim."""
import argparse
import collections
import copy
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / 'docs/eurorack/resource-allocation.json'
START, END = '<!-- RESOURCE_ALLOCATION_START -->', '<!-- RESOURCE_ALLOCATION_END -->'
FIXED = {16: ('SEED_AUDIO_IN_L', 'analog_in'), 17: ('SEED_AUDIO_IN_R', 'analog_in'),
         18: ('SEED_AUDIO_OUT_L', 'analog_out'), 19: ('SEED_AUDIO_OUT_R', 'analog_out'),
         20: ('AGND', 'ground'), 21: ('SEED_3V3A', 'power_out'),
         38: ('SEED_3V3D', 'power_out'), 39: ('SEED_VIN', 'power_in'), 40: ('DGND', 'ground')}
ROLES = {'adc_control': 7, 'cv_presence': 7, 'bypass_presence': 2,
         'bypass_effective': 2, 'fx_led': 2, 'display_i2c': 2, 'sdmmc': 6,
         'sd_detect': 1, 'midi_rx': 1, 'spare': 1}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def source_contract(pedal_revision):
    src = ROOT / 'libDaisy/src'
    seed = (src / 'daisy_seed.h').read_text()
    pins = {d: f'P{p}{n}' for d, p, n in re.findall(
        r'constexpr Pin (D\d+)\s*= Pin\(PORT([A-Z]), (\d+)\)', seed)}
    analog = dict(re.findall(r'constexpr Pin (A\d+)\s*= (D\d+);', seed))
    adc = {f'P{p}{n}' for p, n in re.findall(
        r'constexpr Pin PIN_CHN_\d+\s*= Pin\(PORT([A-Z]), (\d+)\)',
        (src / 'per/adc.cpp').read_text())}
    sd = {f'SDMMC_{name}': pin for pin, name in re.findall(
        r'\*\s+(P[A-Z]\d+)\s+- SDMMC1 (\w+)', (src / 'per/sdmmc.h').read_text())}
    sd_impl = {f'SDMMC_{name}': pin for pin, name in re.findall(
        r'(P[A-Z]\d+)\s+-+> SDMMC1_(\w+)', (src / 'per/sdmmc.cpp').read_text())}
    i2c = {(f'P{p}{n}', kind) for p, n, kind in re.findall(
        r'\{Pin\(PORT([A-Z]),\s*(\d+)\),\s*I2CHandle::Config::Peripheral::I2C_1,'
        r'\s*I2CPinType::(SCL|SDA),\s*GPIO_AF4_I2C1\}', (src / 'per/i2c.cpp').read_text())}
    midi = (src / 'hid/midi.cpp').read_text()
    need('Peripheral::USART_1' in midi, 'Pinned MIDI default is no longer USART1')
    port, pin = re.search(r'rx\s*= Pin\(PORT([A-Z]), (\d+)\)', midi).groups()
    def original(path):
        return subprocess.check_output(['git', '-C', str(ROOT), 'show',
                                        f'{pedal_revision}:{path}'], text=True)
    header = original('t3k_pedal.h')
    def enum(name):
        body = re.search(r'enum ' + name + r' \{(.*?)\};', header, re.S).group(1)
        return {name: int(n) for name, n in re.findall(r'(\w+)\s*= (\d+)', body)}
    pedal = {f'D{n}': name for kind in ['Sw', 'LED'] for name, n in enum(kind).items()}
    knobs = re.search(r'kKnobPins\[6\]\s*= \{([^}]+)\}',
                      original('t3k_pedal.cpp')).group(1)
    knob_pins = re.findall(r'seed::(A\d+)', knobs)
    controls = {}
    for name, index in enum('Knob').items():
        alias = knob_pins[index]; logical = analog[alias]
        pedal[logical] = name
        name = {'OUTPUT_VOLUME': 'OUTPUT', 'NOISE_GATE_THRESHOLD': 'NOISE_GATE'}.get(name, name)
        controls[f'CONTROL_{name}_ADC'] = (logical, alias, index)
    controls['CONTROL_PRESET_ADC'] = (analog['A6'], 'A6', 6)
    nets = dict(re.findall(r'(\w+)\s*= \d+.*?\bnet\s+(/[A-Z0-9_]+)', header))
    pedal = {d: (name, nets.get(name)) for d, name in pedal.items()}
    revision = subprocess.check_output(['git', '-C', str(ROOT / 'libDaisy'),
                                        'rev-parse', 'HEAD'], text=True).strip()
    need(len(sd) == 6 and sd == sd_impl, 'Pinned SD header/implementation map disagrees')
    return pins, analog, adc, sd, i2c, f'P{port}{pin}', pedal, revision, controls


def validate(data, source):
    pins, analog, adc, sd, i2c, rx, pedal, revision, controls = source
    need(data['schema_version'] == 1, 'Unsupported resource schema')
    need(data['evidence']['libdaisy_commit'] == revision, 'Pinned SDK revision changed')
    need(isinstance(data['evidence']['module_native_schematic_available'], bool),
         'Declare whether the module native schematic was available')
    rows, fixed = data['gpio'], data['fixed']
    need(len(rows) == 31 and {r['logical'] for r in rows} == {f'D{i}' for i in range(31)},
         'Standard Seed3 exposes exactly D0-D30, not DFM-only D31/D32')
    for field in ['physical', 'mcu']:
        need(len({r[field] for r in rows}) == 31, f'Duplicate GPIO {field}')
    need(len(fixed) == 9 and {r['physical']: (r['net'], r['direction']) for r in fixed} == FIXED
         and all(r['status'] == 'required' for r in fixed),
         'Fixed audio/power pins disagree with audited datasheet; pin40 must be DGND')
    need({r['physical'] for r in rows + fixed} == set(range(1, 41)), 'Header coverage is not 1-40')
    need(not any('TX' in (r['net'] or '') or r['role'] == 'midi_tx' for r in rows),
         'MIDI TX is not reserved by ADR0004')
    need(collections.Counter(r['role'] for r in rows) == ROLES, 'Unexpected role/count budget')
    need(collections.Counter(r['status'] for r in rows) == {'required': 13, 'reserved': 17, 'spare': 1},
         'Expected 30 assigned/reserved GPIOs and one spare')
    net_rows = {r['net']: r for r in rows if r['net'] is not None}
    need(len(net_rows) == 30, 'Duplicate or missing allocated net')
    need({r['net']: r['logical'] for r in rows if r['role'] == 'display_i2c'}
         == {'DISPLAY_SCL': 'D11', 'DISPLAY_SDA': 'D12'},
         'Display must retain exactly SCL/D11 and SDA/D12, not two clocks or alternate pins')
    adc_rows, fast = [], []
    for row in rows:
        d = row['logical']; n = int(d[1:])
        need(row['physical'] == n + (1 if n <= 14 else 7), f'{d}: wrong physical header')
        need(row['mcu'] == pins[d], f'{d}: MCU pin differs from pinned SDK')
        need((row['pedal_function'], row['pedal_net']) == pedal.get(d, (None, None)),
             f'{d}: original pedal assignment/net differs')
        required = {'adc_control', 'bypass_effective', 'fx_led', 'display_i2c'}
        status = 'required' if row['role'] in required else ('spare' if row['role'] == 'spare' else 'reserved')
        need(row['status'] == status, f'{d}: role/status mismatch')
        directions = {'adc_control': 'analog_in', 'fx_led': 'digital_out',
                      'display_i2c': 'bidirectional', 'spare': 'unassigned'}
        direction = directions.get(row['role'], 'digital_in')
        if row['role'] == 'sdmmc': direction = 'digital_out' if row['net'] == 'SDMMC_CK' else 'bidirectional'
        need(row['direction'] == direction, f'{d}: unsafe or inconsistent GPIO direction')
        if row['role'] == 'adc_control':
            need(row['analog'] in analog and analog[row['analog']] == d and row['mcu'] in adc,
                 f'{d}: invalid or unavailable ADC alias')
            need(row['direction'] == 'analog_in', f'{d}: ADC direction is not analog input')
            adc_rows.append(row)
        else:
            need(row['analog'] is None and row['adc_index'] is None, f'{d}: GPIO claims active ADC')
        if row['exti'] is not None:
            need(row['role'] == 'bypass_effective', f'{d}: presence/display pin must not claim EXTI')
            need(row['exti'] == int(re.search(r'\d+$', row['mcu']).group()), f'{d}: wrong EXTI line')
            fast.append(row['exti'])
        if row['role'] == 'sdmmc':
            need(row['mcu'] == sd.get(row['net']), f'{d}: SD data/command/clock ordering is wrong')
        if row['role'] == 'display_i2c':
            need((row['mcu'], row['net'].removeprefix('DISPLAY_')) in i2c,
                 f'{d}: unsupported I2C1 pin/function')
    need({r['adc_index'] for r in adc_rows} == set(range(7)), 'Duplicate/missing ADC-array index')
    need({r['analog'] for r in adc_rows} == {f'A{i}' for i in range(7)}, 'Expected active A0-A6')
    need({r['net']: (r['logical'], r['analog'], r['adc_index']) for r in adc_rows} == controls,
         'Control net/ADC-array index/pin assignment loses pedal overlap or new PRESET slot6')
    need(sorted(fast) == [1, 4], 'Fast gate EXTI lines must be distinct EXTI1 and EXTI4')
    need(net_rows['MIDI_RX_EXP']['mcu'] == rx == 'PB7', 'USART1 RX must retain PB7/D14')
    need(net_rows['BYPASS_EFFECTIVE_L']['logical'] == 'D23', 'Retain left pedal footswitch GPIO')
    need(net_rows['PROCESS_LED_L']['logical'] == 'D28', 'Retain left pedal status-LED GPIO')
    need(net_rows['PROCESS_LED_R']['logical'] == 'D27', 'Right FX must reuse retired preset LED4 GPIO')
    spare = next(r for r in rows if r['role'] == 'spare')
    need(spare['logical'] == 'D26' and spare['net'] is None, 'Only D26/PD11 is spare')
    arch = data['architecture']
    need(arch['analog_channels'] == 7 and not any(arch[k] for k in ['mux', 'external_adc', 'gpio_expander']),
         'This allocation selects seven direct ADC paths, not implicit expansion hardware')
    need(arch['spare_adc_inputs'] == 0 and arch['adc_aliases_used_digitally'] == ['A7', 'A8', 'A9', 'A10', 'A11'],
         'Unused ADC capabilities are digitally assigned, not spare analog pins')
    need(arch['midi_operation'] == 'deferred', 'Reservation is not a shipping MIDI feature')


def table(data):
    lines = ['| Header | Daisy | MCU | ADC alias / array index | Original pedal | Eurorack allocation | Status | IRQ |',
             '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for r in sorted(data['gpio'], key=lambda r: r['physical']):
        adc = f"{r['analog']} / {r['adc_index']}" if r['analog'] else '—'
        old = r['pedal_function'] or 'Unassigned'
        if r['pedal_net']: old += f" ({r['pedal_net']})"
        irq = f"EXTI{r['exti']}" if r['exti'] is not None else '—'
        lines.append(f"| {r['physical']} | {r['logical']} | {r['mcu']} | {adc} | {old} | {r['function']} (`{r['net'] or 'unassigned'}`) | {r['status']} | {irq} |")
    lines += ['', '| Header | Fixed connection | Function | Direction |', '| --- | --- | --- | --- |']
    for r in sorted(data['fixed'], key=lambda r: r['physical']):
        lines.append(f"| {r['physical']} | `{r['net']}` | {r['function']} | {r['direction']} |")
    return '\n'.join(lines)


def self_test(data, source):
    cases = {}
    def case(name):
        cases[name] = copy.deepcopy(data)
        return cases[name]
    case('duplicate physical')['gpio'][0]['physical'] = data['gpio'][1]['physical']
    case('unavailable ADC')['gpio'][15]['analog'] = 'A12'
    bad = case('reversed SD data')
    bad['gpio'][1]['net'], bad['gpio'][4]['net'] = bad['gpio'][4]['net'], bad['gpio'][1]['net']
    case('claim MIDI TX')['gpio'][13]['net'] = 'MIDI_TX_EXP'
    case('wrong ground pin')['fixed'][-1]['net'] = 'PG3'
    case('presence steals EXTI4')['gpio'][9]['exti'] = 4
    case('duplicate ADC index')['gpio'][15]['adc_index'] = 6
    case('DFM-only GPIO')['gpio'][30]['logical'] = 'D31'
    case('CV presence driven as output')['gpio'][0]['direction'] = 'digital_out'
    case('reversed pedal rotary net')['gpio'][1]['pedal_net'] = '/ROTARY1'
    for field in ['adc_index', 'net']:
        bad = case(f'swapped control {field}')
        bad['gpio'][15][field], bad['gpio'][16][field] = bad['gpio'][16][field], bad['gpio'][15][field]
    case('VIN direction reversed')['fixed'][7]['direction'] = 'power_out'
    case('fixed power pin not required')['fixed'][6]['status'] = 'reserved'
    bad = case('two I2C clocks and no data')
    bad['gpio'][12].update(role='cv_presence', net='CV_NOISE_GATE_PRESENT', direction='digital_in', status='reserved')
    bad['gpio'][13].update(role='display_i2c', net='SCL', direction='bidirectional', status='required')
    bad = case('alternate I2C clock steals presence reservation')
    bad['gpio'][11].update(role='cv_presence', net='CV_NOISE_GATE_PRESENT', direction='digital_in', status='reserved')
    bad['gpio'][13].update(role='display_i2c', net='DISPLAY_SCL', direction='bidirectional', status='required')
    for name, changed in cases.items():
        try: validate(changed, source)
        except ValueError: continue
        raise ValueError(f'Negative self-test was incorrectly accepted: {name}')
    print(f'PASS: {len(cases)} deliberate resource errors rejected', file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allocation', type=Path, default=MODEL)
    parser.add_argument('--table', action='store_true', help='Print stable Markdown tables')
    parser.add_argument('--check', action='store_true', help='Check generated table block in interfaces.md')
    parser.add_argument('--self-test', action='store_true', help='Reject deliberate collision/mapping mistakes')
    args = parser.parse_args()
    try:
        data = json.loads(args.allocation.read_text())
        source = source_contract(data['evidence']['pedal_reference_commit']); validate(data, source)
        if args.self_test: self_test(data, source)
        rendered = table(data)
        if args.check:
            doc = (ROOT / 'docs/eurorack/interfaces.md').read_text()
            need(doc.count(START) == doc.count(END) == 1, 'Missing/duplicate resource table markers')
            actual = doc.split(START, 1)[1].split(END, 1)[0].strip()
            need(actual == rendered, 'Resource table differs; regenerate with --table')
        if args.table: print(rendered)
        else: print('PASS: 31 GPIOs / 9 fixed pins; 7 ADC paths; 30 assigned + 1 spare; source contract checked')
        return 0
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
