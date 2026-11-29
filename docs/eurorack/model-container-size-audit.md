# NAM container size audit and public fixture pilot

Date: 2026-11-28. Owners: [#7](https://github.com/tahoma/t3k-diy-euro/issues/7) for the catalog/payload
contract, [#25](https://github.com/tahoma/t3k-diy-euro/issues/25) for device bounds and compatibility,
and [#26](https://github.com/tahoma/t3k-diy-euro/issues/26)/
[#32](https://github.com/tahoma/t3k-diy-euro/issues/32) for producer/UI enforcement.

This investigation distinguishes the downloadable `.nam` JSON file from the converted `.namb`
container stored on-device. It supplies an initial public-fixture sample, not a random sample or
census of the TONE3000 catalog. See the [capacity/selector study](preset-capacity-and-selection.md)
for bank arithmetic and the open slot-count/selector decisions.

## Which maximum matters?

The format has finite field widths, but the current reader has no small per-model byte limit that
would guarantee the earlier 75-example capacity estimate.

| Layer                                        | Existing size boundary                                                               | Meaning                                                                                                                 |
| ---                                          | ---                                                                                  | ---                                                                                                                     |
| Raw `.nam` JSON                              | No small project-wide file-byte bound is established.                                | Text formatting, metadata, extra submodels and architecture affect download size; it is not the stored binary size.     |
| Generic `.namb` format                       | Unsigned 32-bit `total_size`: at most 4,294,967,295 bytes representable.             | A format ceiling, not practical module capacity or an accepted firmware allocation.                                     |
| Supported A2-Lite weights                    | Exactly 1,871 float32 values = 7,484 bytes.                                          | Fixed weight payload for the generated engine; container/configuration bytes remain separate.                           |
| Current browser converter with 1,871 weights | Config payload at most 65,535 bytes; resulting outer container at most 73,104 bytes. | `align4(32 + 48 + 4 + 65,535) + 7,484`; a converter/layout ceiling, not an observed model size or accepted product cap. |
| Observed compatible pilot containers         | 7,980 bytes each.                                                                    | Eleven distinct compatible files in this convenience sample; not a universal maximum.                                   |

The browser converter writes a 32-byte header, 48-byte metadata block, a four-byte model-block
prefix and variable configuration, then four-byte padding and float32 weights. The reader checks
bounds/alignment, CRC and the generated engine's shape. It does not require the bundled fixture's
7,980-byte total size. A host probe also accepted that fixture after extending it to 8,192 bytes
and updating declared size/CRC: parse, CRC and A2-Lite shape checks all passed. Padding alone can
therefore invalidate a capacity assumption based on exactly 7,980 bytes without changing weights.

The 73,104-byte ceiling is specific to the current browser writer's outer configuration-size
field and exact accepted weight count. It is not a restriction imposed by the generic reader on
all valid `.namb` inputs. There is no reason to reserve that much per normal model; a smaller
canonical encoding/maximum must be an explicit producer/device compatibility contract.

NAM+IR is also not a universal worst case without payload bounds. If maximum allowed NAM and IR
sizes are `M` and `I`, the current two-block policy needs `M + max(M, I)` asset bytes per full preset,
plus its entry/alignment overhead. NAM+IR is the larger combination only when `I >= M`; unrestricted
large NAM containers can make two-NAM presets larger.

## Public pilot: selection and measurements

The bounded sample includes all eight `.nam` files published in the official WebAssembly demo,
all three `.nam` test fixtures in the official TONE3000 plugin, and NAMCore's `A2.nam` example.
Twelve files totaling **4,057,268 raw bytes** were downloaded from commit-pinned GitHub URLs.
There was no TONE3000 catalog crawl or authenticated catalog download.

For every file, the project browser converter selected slimmable factor `0.0`; the resulting binary
was checked by the pinned C reader using `namb_parse`, `namb_verify_crc` and `namb_check_a2lite`.
Eleven files passed all three checks with 1,871 weights. One legacy A1 demo converted successfully
but had 13,802 weights and failed the A2-Lite shape check; it is excluded from the compatible statistics.

| Compatible A2-Lite sample (11 files) | Minimum |  Median | Maximum |
| ---                                  |    ---: |    ---: |    ---: |
| Raw `.nam` JSON bytes                | 294,513 | 295,666 | 665,758 |
| Converted `.namb` bytes              |   7,980 |   7,980 |   7,980 |

The converted-size histogram has one observed bin: **7,980 bytes × 11**. These are eleven unique
raw SHA-256 hashes, eleven unique converted hashes and eleven unique weight-payload hashes.
They are distinct file/weight contents, but that does not make the convenience selection a
statistically representative or independent sample of all creators or training configurations.
Every compatible file had the same 413-byte model-block content and weights starting at byte 496.
The sample therefore exercises distinct weight payloads but only one canonical model configuration.

| Public example                          | Raw JSON bytes | Converted bytes | Classification    |
| ---                                     |           ---: |            ---: | ---               |
| `neural-amp-modeler-wasm/5153.nam`      |        294,513 |           7,980 | A2-Lite: accepted |
| `neural-amp-modeler-wasm/ac10.nam`      |        294,813 |           7,980 | A2-Lite: accepted |
| `neural-amp-modeler-wasm/ampeg.nam`     |        295,734 |           7,980 | A2-Lite: accepted |
| `neural-amp-modeler-wasm/deluxe-a2.nam` |        294,661 |           7,980 | A2-Lite: accepted |
| `neural-amp-modeler-wasm/deluxe.nam`    |        420,927 |          55,636 | A1: excluded      |
| `neural-amp-modeler-wasm/dumble.nam`    |        297,661 |           7,980 | A2-Lite: accepted |
| `neural-amp-modeler-wasm/jc.nam`        |        298,849 |           7,980 | A2-Lite: accepted |
| `neural-amp-modeler-wasm/jcm.nam`       |        295,666 |           7,980 | A2-Lite: accepted |
| `NeuralAmpModelerCore/A2.nam`           |        665,758 |           7,980 | A2-Lite: accepted |
| `tone3000-plugin/a2-am-test-2.nam`      |        294,533 |           7,980 | A2-Lite: accepted |
| `tone3000-plugin/a2-amp-cab-test.nam`   |        295,001 |           7,980 | A2-Lite: accepted |
| `tone3000-plugin/a2-amp-test.nam`       |        309,152 |           7,980 | A2-Lite: accepted |

The [CSV](data/model-container-size-pilot.csv) contains each source URL, repository commit/path,
raw/converted sizes, weight count, reader outcomes and raw/converted/weight hashes. No downloaded
model weights or JSON payloads are included in this repository.

## What the result supports

The small sample supports the expectation that normal standard A2-Lite captures canonicalize to
approximately 8 KiB even when their downloadable JSON sizes differ substantially. It does not
establish an upper percentile or maximum across the catalog, prove every possible accepted
configuration fits 8 KiB, or turn 75 example presets into a guaranteed product capacity.

An **8 KiB canonical-container cap** is a candidate to evaluate: all eleven observed files fit,
with 212 bytes above their current 7,980-byte size. It remains a proposal. Adopting it would require
an explicit encoding/padding/compatibility decision and matching validation in firmware, CLI and
browser, rather than silently rejecting previously accepted inputs or relying on corpus averages.
The sample cannot replace those enforced bounds.

A broader corpus review should record its selection method, catalog/date coverage, compatibility
failures and conversion version, then measure converted bytes as well as raw bytes. Existing
user-supplied model collections or an authorized provider dataset would avoid confusing a small
public fixture set with a catalog-wide distribution. The
[TONE3000 API reference](https://www.tone3000.com/api) requires authorized access and does not expose
a converted-container byte-size field. No authenticated catalog query or download was attempted;
a broad catalog distribution was not measured.

## Provenance and reproduction

Primary sources:

- [TONE3000 WebAssembly demo models](https://github.com/tone-3000/neural-amp-modeler-wasm/tree/c907574c20216c33892142809f854f75f746ee23/ui/public/models), commit `c907574c20216c33892142809f854f75f746ee23`.
- [TONE3000 plugin fixtures](https://github.com/tone-3000/tone3000-plugin/tree/929a400d7d6baf363f9fa647dbf75204371aef81/test/files), commit `929a400d7d6baf363f9fa647dbf75204371aef81`.
- [NAMCore A2 example](https://github.com/sdatkinson/NeuralAmpModelerCore/blob/d3189ed482ded880c128bf312941266c4fa5ceec/example_models/A2.nam), commit `d3189ed482ded880c128bf312941266c4fa5ceec`.
- [Binary format specification](https://github.com/tone-3000/nam-binary-loader#file-format-overview), including 32-bit total-size and variable model/weight offsets.
- Local [browser converter](../../app/src/lib/namb.ts) and [pinned reader](../../embedded/namb/namb_reader.c); embedded commit `b84b60c652cb386ea341be50b8c665ae8a489cff`.

The converter source was unchanged from project commit `0bf9a39cb6200785777e7c0d72854018ecd937f2`.
Its SHA-256 was `c87f045ddd5a4de510b4bbdc8c7d864d4625d58659172a016c4251fbc2fa7f31`;
the reader source SHA-256 was `c93a4575a636fbffcb05baa803858ab4cdc6117a39a6ed669382b74d30a25de0`.

Reproduction procedure, with outputs outside the checkout:

1. Read the CSV's twelve pinned `source_url` values and verify every downloaded raw SHA-256.
2. Compile the exact project converter with the installed TypeScript compiler:
   `app/node_modules/.bin/tsc app/src/lib/namb.ts --target ES2022 --module commonjs --skipLibCheck --outDir /private/tmp/t3k-public-namb-study/converter`.
3. Run exported `convertNamToNamb(JSON.parse(raw), 0.0)` under Node; record bytes, weight count and hashes.
4. Compile a host probe against `embedded/namb/namb_reader.c` using `cc -std=c99 -O2 -I embedded/namb`.
   Call parse, CRC and A2-Lite shape checks on each resulting file; exclude incompatible models from
   compatible statistics and record the reason rather than dropping them silently.
5. Compare raw/converted/weight-payload hashes and recompute statistics from unique compatible files.

The complete temporary reproduction script and evidence are in `/private/tmp/t3k-public-namb-study/`
on the audit machine (`run-study.py`, `manifest.json`, `summary.json`, `aggregate.csv`, converter and
probe). The committed CSV supplies durable source/hash provenance even when temporary downloads
are removed. This is a size/compatibility investigation; it does not measure audio accuracy,
preset-loading latency, analog selector behavior or target CPU/RAM headroom.
