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
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / 'docs/eurorack/resource-allocation.json'
START, END = '<!-- RESOURCE_ALLOCATION_START -->', '<!-- RESOURCE_ALLOCATION_END -->'
BANDS_START, BANDS_END = '<!-- FRONTEND_ID_BANDS_START -->', '<!-- FRONTEND_ID_BANDS_END -->'
FIXED = {16: ('SEED_AUDIO_IN_L', 'analog_in'), 17: ('SEED_AUDIO_IN_R', 'analog_in'),
         18: ('SEED_AUDIO_OUT_L', 'analog_out'), 19: ('SEED_AUDIO_OUT_R', 'analog_out'),
         20: ('AGND', 'ground'), 21: ('SEED_3V3A', 'power_out'),
         38: ('SEED_3V3D', 'power_out'), 39: ('SEED_VIN', 'power_in'), 40: ('DGND', 'ground')}
ROLES = {'adc_control': 7, 'cv_presence': 7, 'bypass_presence': 2,
         'bypass_effective': 2, 'fx_led': 2, 'display_i2c': 2,
         'midi_rx': 1, 'adc_frontend_id': 1, 'encoder_phase': 2, 'encoder_push': 1, 'spare': 4}
SPARES = {'D1', 'D2', 'D6', 'D25'}
ENCODER = {'PRESET_ENCODER_A': ('D3', 'encoder_phase'),
           'PRESET_ENCODER_B': ('D4', 'encoder_phase'),
           'PRESET_ENCODER_PUSH': ('D5', 'encoder_push')}
PRESENCE = {'CV_INPUT_GAIN_PRESENT': 'D0', 'CV_OUTPUT_PRESENT': 'D7',
            'CV_BASS_PRESENT': 'D8', 'CV_MID_PRESENT': 'D9', 'CV_TREBLE_PRESENT': 'D10',
            'CV_NOISE_GATE_PRESENT': 'D13', 'CV_PRESET_PRESENT': 'D26',
            'BYPASS_GATE_PRESENT_L': 'D29', 'BYPASS_GATE_PRESENT_R': 'D30'}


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
    # Historical SDK audit only; SD has no active/reserved v1 pin allocation.
    sd = {f'SDMMC_{name}': pin for pin, name in re.findall(
        r'\*\s+(P[A-Z]\d+)\s+- SDMMC1 (\w+)', (src / 'per/sdmmc.h').read_text())}
    sd_impl = {f'SDMMC_{name}': pin for pin, name in re.findall(
        r'(P[A-Z]\d+)\s+-+> SDMMC1_(\w+)', (src / 'per/sdmmc.cpp').read_text())}
    i2c = {(f'P{p}{n}', kind) for p, n, kind in re.findall(
        r'\{Pin\(PORT([A-Z]),\s*(\d+)\),\s*I2CHandle::Config::Peripheral::I2C_1,'
        r'\s*I2CPinType::(SCL|SDA),\s*GPIO_AF4_I2C1\}', (src / 'per/i2c.cpp').read_text())}
    spi_source = (src / 'per/spi.cpp').read_text()
    spi3 = {}
    for signal in ['sclk', 'miso', 'mosi', 'nss']:
        block = re.search(r'static pin_alt_spi spi3_pins_' + signal
                          + r'\[\]\s*=\s*\{(.*?)\};', spi_source, re.S)
        need(block is not None, f'Pinned SPI3 {signal} table is missing')
        spi3[signal] = {f'P{p}{n}' for p, n in re.findall(
            r'Pin\(PORT([A-Z]),\s*(\d+)\),\s*GPIO_AF\d+_SPI3', block.group(1))}
    need(re.search(r'bool enable_ss\s*=\s*config_\.nss != Config::NSS::SOFT', spi_source),
         'Pinned SPI driver no longer establishes software-NSS pin ownership')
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
    return pins, analog, adc, sd, i2c, f'P{port}{pin}', pedal, revision, controls, spi3


def validate(data, source):
    pins, analog, adc, _sd_reference, i2c, rx, pedal, revision, controls, spi3 = source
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
    need(collections.Counter(r['status'] for r in rows) == {'required': 18, 'reserved': 9, 'spare': 4},
         'Expected 18 required + 9 reserved GPIOs and four spares')
    net_rows = {r['net']: r for r in rows if r['net'] is not None}
    need(len(net_rows) == 27, 'Duplicate or missing allocated net')
    spares = [r for r in rows if r['role'] == 'spare']
    need({r['logical'] for r in spares} == SPARES and all(r['net'] is None for r in spares),
         'D1/D2/D6/D25 remain unassigned spares; SPI is a preference, not an allocation')
    need(not any((r['net'] or '').startswith(('SDMMC_', 'SD_CARD_')) for r in rows),
         'No v1 SD bus or card-detect net is allocated')
    need({r['net']: r['logical'] for r in rows if r['role'] == 'display_i2c'}
         == {'DISPLAY_SCL': 'D11', 'DISPLAY_SDA': 'D12'},
         'Display must retain exactly SCL/D11 and SDA/D12, not two clocks or alternate pins')
    adc_rows, id_rows, fast = [], [], []
    for row in rows:
        d = row['logical']; n = int(d[1:])
        need(row['physical'] == n + (1 if n <= 14 else 7), f'{d}: wrong physical header')
        need(row['mcu'] == pins[d], f'{d}: MCU pin differs from pinned SDK')
        need((row['pedal_function'], row['pedal_net']) == pedal.get(d, (None, None)),
             f'{d}: original pedal assignment/net differs')
        required = {'adc_control', 'bypass_effective', 'fx_led', 'display_i2c', 'adc_frontend_id',
                    'encoder_phase', 'encoder_push'}
        status = 'required' if row['role'] in required or row['net'] == 'CV_PRESET_PRESENT' else ('spare' if row['role'] == 'spare' else 'reserved')
        need(row['status'] == status, f'{d}: role/status mismatch')
        directions = {'adc_control': 'analog_in', 'adc_frontend_id': 'analog_in',
                      'fx_led': 'digital_out',
                      'display_i2c': 'bidirectional', 'spare': 'unassigned'}
        direction = directions.get(row['role'], 'digital_in')
        need(row['direction'] == direction, f'{d}: unsafe or inconsistent GPIO direction')
        if row['role'] in {'adc_control', 'adc_frontend_id'}:
            need(row['analog'] in analog and analog[row['analog']] == d and row['mcu'] in adc,
                 f'{d}: invalid or unavailable ADC alias')
            need(row['direction'] == 'analog_in', f'{d}: ADC direction is not analog input')
            (adc_rows if row['role'] == 'adc_control' else id_rows).append(row)
        else:
            need(row['analog'] is None and row['adc_index'] is None, f'{d}: GPIO claims active ADC')
        if row['exti'] is not None:
            need(row['role'] == 'bypass_effective', f'{d}: only effective bypass inputs may claim EXTI')
            need(row['exti'] == int(re.search(r'\d+$', row['mcu']).group()), f'{d}: wrong EXTI line')
            fast.append(row['exti'])
        if row['role'] == 'display_i2c':
            need((row['mcu'], row['net'].removeprefix('DISPLAY_')) in i2c,
                 f'{d}: unsupported I2C1 pin/function')
    need({r['adc_index'] for r in adc_rows} == set(range(7)), 'Duplicate/missing ADC-array index')
    need({r['analog'] for r in adc_rows} == {f'A{i}' for i in range(7)}, 'Expected active A0-A6')
    need({r['net']: (r['logical'], r['analog'], r['adc_index']) for r in adc_rows} == controls,
         'Control net/ADC-array index/pin assignment loses pedal overlap or new PRESET slot6')
    need(len(id_rows) == 1 and (id_rows[0]['net'], id_rows[0]['logical'],
         id_rows[0]['analog'], id_rows[0]['adc_index']) == ('FRONTEND_ID_ADC', 'D22', 'A7', 7),
         'Frontend ID must use required A7/D22/PA5/header29 at ADC scan index7')
    need({r['adc_index'] for r in adc_rows + id_rows} == set(range(8)),
         'Expected eight ADC scan slots: seven controls then frontend ID')
    need(sorted(fast) == [1, 4], 'Fast gate EXTI lines must be distinct EXTI1 and EXTI4')
    need(net_rows['MIDI_RX_EXP']['mcu'] == rx == 'PB7', 'USART1 RX must retain PB7/D14')
    need(net_rows['BYPASS_EFFECTIVE_L']['logical'] == 'D23', 'Retain left pedal footswitch GPIO')
    need(net_rows['PROCESS_LED_L']['logical'] == 'D28', 'Retain left pedal status-LED GPIO')
    need(net_rows['PROCESS_LED_R']['logical'] == 'D27', 'Right FX must reuse retired preset LED4 GPIO')
    need({r['net']: r['logical'] for r in rows
          if r['role'] in {'cv_presence', 'bypass_presence'}} == PRESENCE,
         'Retain required PRESET presence and eight future presence inputs on the same Seed GPIOs')
    need(all(r['role'] == ('cv_presence' if net.startswith('CV_') else 'bypass_presence')
             for net, r in net_rows.items() if net in PRESENCE),
         'CV and bypass presence signals have inconsistent roles')
    arch = data['architecture']
    need(arch['analog_channels'] == 8 and arch['control_adc_channels'] == 7 and not any(arch[k] for k in ['mux', 'external_adc', 'gpio_expander']),
         'This allocation selects seven control ADC paths plus frontend ID, without expansion hardware')
    need(arch['pot_cv_topology'] == 'hardware_normalled_replacement'
         and arch['parameter_pot_cv_pairs'] == 6 and not arch['preset_pot_present']
         and arch['preset_cv_adc_channels'] == 1
         and arch['bypass_topology'] == 'hardware_normalled_toggle_gate'
         and arch['bypass_debounce'] == 'toggle_only_before_hardware_normaling',
         'Six parameter pot/CV pairs retain normaling; PRESET has CV plus encoder, and bypass debounce stays upstream')
    need(arch['spare_adc_inputs'] == 1 and arch['spare_adc_aliases'] == ['A10']
         and analog['A10'] == 'D25' and pins['D25'] in adc
         and arch['adc_aliases_used_digitally'] == ['A8', 'A9', 'A11'],
         'A10/D25 is the one spare ADC-capable pad; A8/A9/A11 remain digitally allocated')
    need(arch['sd_expansion'] == {
        'status': 'deferred_after_v1', 'decision_issue': 9, 'driver_reserved': False,
        'driver_initialization': 'not_selected_for_v1', 'reserved_gpio_pads': 0,
        'reserved_interboard_contacts': 0, 'reserved_interboard_routes': 0,
        'socket_reserved': False, 'pcb_space_reserved': False, 'panel_space_reserved': False,
        'media_power_reserved': False, 'backend_reserved': False,
        'future_compatibility': 'reviewed_reallocation_and_possible_processing_board_revision'},
        'SD is deferred with no v1 resources, routes, driver or media subsystem reservation')
    need({r['net']: (r['logical'], r['role']) for r in rows
          if r['role'] in {'encoder_phase', 'encoder_push'}} == ENCODER,
         'Require encoder A/D3, B/D4 and PUSH/D5 without claiming other inputs')
    validate_preset_selector(arch['preset_selector'])
    spi = arch['preferred_spi_expansion']
    for signal in ['sclk', 'miso', 'mosi']:
        logical = spi['signal_pins'][signal]
        need(logical in SPARES and pins[logical] in spi3[signal],
             f'Preferred SPI3 {signal} differs from the pinned alternate-function table')
    need(spi['signal_pins']['software_cs'] in SPARES
         and spi['signal_pins']['software_cs'] != 'D23',
         'SPI software CS cannot appropriate the PA4/D23 bypass input')
    need(spi == {
        'status': 'preferred_only', 'peripheral': 'SPI_3',
        'signal_pins': {'sclk': 'D2', 'miso': 'D1', 'mosi': 'D6', 'software_cs': 'D25'},
        'direction': 'two_lines_full_duplex', 'nss_mode': 'software',
        'reserved_gpio_pads': 0, 'reserved_interboard_contacts': 4,
        'reserved_interboard_routes': 4, 'power_reserved': False, 'peripheral_reserved': False,
        'driver_initialization': 'not_selected_for_v1',
        'sd_over_spi': 'requires_later_backend_and_qualification',
        'native_sdmmc_with_encoder_option': 'not_preserved', 'concurrent_sd_spi': 'not_promised',
        'reservation_scope': 'generic_internal_gpio_exposure_only', 'device_reserved': False,
        'interboard_interface': {
            'scope': 'internal_processor_to_frontend_only',
            'exposure_nets': {'EXP_GPIO_D1': 'D1', 'EXP_GPIO_D2': 'D2',
                              'EXP_GPIO_D6': 'D6', 'EXP_GPIO_D25': 'D25'},
            'dedicated_signal_contacts': True,
            'ground_return': 'nearby_DGND_shared_connector_budget',
            'connector_part_selected': False, 'contact_numbers_selected': False,
            'parts_connector_issues': [20, 34], 'logic_voltage_v': 3.3,
            'external_user_port': False, 'power_contacts': 0, 'power_budget_ma': 0,
            'power_available': 'unpromised', 'mating': 'power_off_only',
            'unpowered_behavior': 'must_be_reviewed_before_future_addon'},
        'optional_local_access': {
            'required': False, 'options': ['testpads', '2x3_DNP_header'],
            'eligibility': 'only_if_space_is_free_in_issue_20',
            'signal_contacts': 4, 'ground_contacts': 2, 'ground_net': 'DGND',
            'power_contacts': 0, 'power_budget_ma': 0, 'footprint_selected': False,
            'part_selected': False, 'pin_numbers_selected': False}},
        'Expose four spare internal GPIOs with DGND; do not reserve SPI/SD function, power or a required local header')
    need(arch['processor_boot_identity'] == {
        'status': 'first_board_provision', 'logical': spi['signal_pins']['software_cs'],
        'analog': 'A10', 'expansion_net': 'EXP_GPIO_D25', 'interboard_contact': 'J1.30',
        'baseline_code': 0, 'baseline_stuffing': 'bias_fitted_code_resistor_unstuffed',
        'runtime_role': 'preferred_software_cs', 'sampling': 'startup_only_when_enabled',
        'firmware_enabled': False},
        'Provision Processor ID at boot on D25/A10 while retaining runtime software CS')
    need(arch['source_presence'] == 'required_preset_and_future_midi' and arch['presence_interface'] == {
        'required_interboard_contacts': 1, 'required_interboard_routes': 1,
        'reserved_interboard_contacts': 8, 'reserved_interboard_routes': 8,
        'required_nets': ['CV_PRESET_PRESENT'],
        'future_midi_only_nets': ['CV_INPUT_GAIN_PRESENT', 'CV_OUTPUT_PRESENT', 'CV_BASS_PRESENT',
                                  'CV_MID_PRESENT', 'CV_TREBLE_PRESENT', 'CV_NOISE_GATE_PRESENT',
                                  'BYPASS_GATE_PRESENT_L', 'BYPASS_GATE_PRESENT_R'],
        'logic_voltage_v': 3.3, 'active_level': 'high', 'core_default_level': 'low',
        'v1_usage': 'preset_required_other_eight_ignored', 'hardware_normaling_independent': True,
        'hardware_normaling_scope': 'six_parameter_pairs_and_bypass',
        'sensing_qualified': False,
        'capability_enablement': 'preset_qualification_issues_24_28_future_midi_issue_56',
        'capability_source': 'qualified_frontend_profile_table',
        'unequipped_low_meaning': 'unknown_not_unpatched', 'parts_connector_issues': [20, 34]},
        'Require PRESET presence/contact/route without qualifying it; retain eight future MIDI flags')
    frontend = arch['frontend_variant']
    need({k: v for k, v in frontend.items() if k != 'code_bands'} == {
        'net': 'FRONTEND_ID_ADC', 'method': 'resistor_divider',
        'interpretation': 'ratiometric_voltage_bands',
        'sampling': 'stable_sample_latch_before_audio_startup',
        'adc_scan_after_latch': 'allowed_without_profile_reselection',
        'profile_table': 'explicit_qualified_table',
        'profile_table_fields': ['channel_mode', 'revision', 'capabilities'],
        'channel_modes': ['mono', 'stereo'], 'guard_bands_required': True,
        'near_zero': 'invalid', 'near_full_scale': 'invalid', 'unknown_code': 'invalid',
        'open_short': 'must_land_in_invalid_bands', 'hot_swap': False,
        'resistor_implementation_issues': [20, 34, 24],
        'invalid_code_diagnostic': 'does_not_identify_physical_fault_cause',
        'adc_source_impedance_issues': [24, 14],
        'presence_sensing_field_meaning': 'qualified_future_midi_presence_sensing'},
        'Frontend ID must latch a guarded ratiometric profile before audio; invalid codes do not diagnose faults')
    validate_frontend_bands(frontend['code_bands'])
    need(arch['midi_operation'] == 'deferred', 'Reservation is not a shipping MIDI feature')


def validate_preset_selector(selector):
    need(selector == {
        'status': 'accepted_design_contract', 'decision_issue': 7,
        'manual_control': 'push_quadrature_encoder',
        'signal_pins': {'phase_a': 'D3', 'phase_b': 'D4', 'push': 'D5'},
        'cv_input': {'net': 'CONTROL_PRESET_ADC', 'logical': 'D21', 'analog': 'A6', 'adc_index': 6},
        'cv_presence': {'net': 'CV_PRESET_PRESENT', 'logical': 'D26', 'required': True,
                        'patched_zero_detection_required': True},
        'existing_parameter_pot_cv_contract': 'unchanged_six_hardware_normalled_pairs',
        'supported_slots': 61,
        'cv_mapping': {
            'min_v': 0, 'max_v': 5, 'steps_per_volt': 12,
            'display_min': 1, 'display_max': 61, 'stable_id_min': 0, 'stable_id_max': 60,
            'center_voltage_formula': 'stable_slot_id/12',
            'population_mapping': 'fixed_full_range_not_rescaled',
            'below_range': 'clamp_first_slot', 'above_range': 'clamp_last_slot',
            'boundary_filtering': 'pending_issues_24_28'},
        'source_priority': 'patched_cv_over_encoder',
        'manual_behavior': {
            'scope': 'manual_ownership_only', 'turn': 'browse_candidate_only',
            'short_push': 'request_browsed_candidate',
            'same_active_push': {'action': 'manual_confirmation', 'reload': False,
                                 'cancel_different_pending_request': True,
                                 'update_remembered_manual_identity': True, 'persistence_eligible': True},
            'button_gestures': {'max_actions_per_physical_push': 1, 'long_push_extra_action': 'none',
                                'double_push_extra_action': 'none', 'hold_repeat': False},
            'scroll': {'clockwise': 'increment_one_per_detent',
                       'counterclockwise': 'decrement_one_per_detent',
                       'stable_id_min': 0, 'stable_id_max': 60, 'wrap': False, 'acceleration': False}},
        'startup': {'cv_patched': 'follow_live_stable_cv',
                    'cv_unpatched': 'restore_last_successful_manual_identity',
                    'without_valid_saved_identity': {'display_slot': 1, 'stable_id': 0},
                    'preset_load_failure': 'existing_dry_or_last_working_contract'},
        'cv_unplug': {
            'with_active_preset': 'retain_committed_active_preset_without_new_load',
            'unpublished_cv_requests': 'invalidate_on_unplug',
            'active_candidate_seed': 'committed_active_identity', 'discard_old_browse_candidate': True,
            'without_active_preset': {'audio': 'remain_dry',
                                      'candidate': 'remembered_manual_identity_or_stable_id0',
                                      'load': 'fresh_manual_push_required'}},
        'persistence': {
            'required_for_manual_startup': True,
            'update_only_after': 'successful_manual_activation_or_same_active_confirmation',
            'excluded_events': ['cv_activation', 'encoder_turn', 'manual_request_before_success',
                                'failed_request', 'superseded_request', 'cv_unplug_retention'],
            'backend': 'unselected', 'storage_location': 'unselected',
            'storage_area_reserved': False, 'new_hardware_reserved': False,
            'write_coalescing_and_wear_policy': 'unselected', 'power_loss_window': 'unselected',
            'saved_identity_validation_and_catalog_replacement_policy': 'unselected'},
        'encoder_while_cv_patched': {'turn': 'ignore', 'push': 'ignore', 'display': 'cv_selection',
                                     'queue_gestures': False, 'update_hidden_manual_candidate': False},
        'open_ux': [],
        'open_implementation': ['encoder_part_and_edge_capture_qualification',
                                'cv_boundary_filtering_and_error_budget',
                                'persistence_backend_and_durability_policy',
                                'catalog_replacement_and_saved_identity_validation'],
        'recovery_binding': 'not_adopted', 'part_selected': False,
        'firmware_enabled': False, 'cv_presence_qualified': False,
        'pending_issues': [20, 24, 28]},
        'Require all accepted selector UX while leaving implementation and persistence backend unselected')
    cv = selector['cv_mapping']
    ids = list(range(cv['stable_id_min'], cv['stable_id_max'] + 1))
    centers = [Fraction(slot, cv['steps_per_volt']) for slot in ids]
    displays = [slot + 1 for slot in ids]
    need(len(ids) == selector['supported_slots'] == 61
         and ids == list(range(61)) and displays == list(range(1, 62))
         and centers[0] == cv['min_v'] == 0 and centers[-1] == cv['max_v'] == 5
         and all(b - a == Fraction(1, 12) for a, b in zip(centers, centers[1:])),
         'All 61 fixed nominal centers must span 0-5 V at one preset per semitone')


def validate_frontend_bands(bands):
    need({k: v for k, v in bands.items() if k != 'codes'} == {
        'raw_bits': 16, 'normalization': 'raw/65536', 'normalization_denominator': 65536,
        'raw_domain_min_inclusive': 0, 'raw_domain_max_exclusive': 65536,
        'boundaries': 'inclusive_min_exclusive_max', 'band_map_policy': 'permanent',
        'assigned_code_reuse': 'forbidden', 'reserved_codes': 'reject_no_default_no_auto_enable',
        'initial_assignment_revision': 'dev_v1_inserted_before_hardware_and_firmware_2026_11_28',
        'divider': {'pull_up_ohms': 10000, 'pull_up_tolerance_ppm': 2500,
                    'coding_resistor_tolerance_ppm': 15000, 'comparison_bits': 10,
                    'non_resistor_error_counts': 8},
        'future_assignment_requires': ['explicit_qualified_profile_and_capability_entry', 'firmware_support'],
        'gaps': 'invalid', 'low_rail_invalid': {'min_inclusive': 0, 'max_exclusive': 1024},
        'high_rail_invalid': {'min_inclusive': 64512, 'max_exclusive': 65536}},
        'Frontend code convention, permanent assignment policy or invalid rail bands changed')
    codes = bands['codes']
    need(len(codes) == 16, 'Define every frontend ID code 0x0-0xF, including unassigned codes')
    profiles = {0: ('dev_v1', None, None), 1: ('mono_v1', 1, False),
                2: ('stereo_v1', 2, False), 5: ('dev_v2', None, None)}
    retired = {3: 'mono_v2', 4: 'stereo_v2'}
    permanent_resistors = (330, 1000, 1800, 2700, 3900, 5100)
    e24 = (10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91)
    e24_ohms = {value * 10**decade for value in e24 for decade in range(5)}
    divider = bands['divider']
    pull_up = divider['pull_up_ohms']
    pull_up_tol = Fraction(divider['pull_up_tolerance_ppm'], 1_000_000)
    coding_tol = Fraction(divider['coding_resistor_tolerance_ppm'], 1_000_000)
    comparison_scale = 1 << divider['comparison_bits']
    raw_scale = bands['normalization_denominator']
    raw_step = raw_scale // comparison_scale
    sample_error = Fraction(divider['non_resistor_error_counts'] + 1, comparison_scale)
    for n, code in enumerate(codes):
        assignment, channels, sensing = profiles.get(n, (retired.get(n), None, None))
        status = 'assigned' if n in profiles else 'retired' if n in retired else 'reserved'
        resistance = code['coding_resistor_ohms']
        need(type(resistance) is int and resistance in e24_ohms,
             f'Frontend code 0x{n:X}: use a single E24 coding resistor')
        nominal = Fraction(resistance, resistance + pull_up)
        if assignment is not None:
            need(resistance == permanent_resistors[n], f'Frontend code 0x{n:X}: coding resistor changed')
        if n < 3:  # Preserve the original windows for the three earliest assignments.
            center = 2048 + 4096 * n
        else:
            center = round(nominal * comparison_scale) * raw_step
        lower, upper = center - 16 * raw_step, center + 16 * raw_step
        lower_ratio, upper_ratio = Fraction(lower, raw_scale), Fraction(upper, raw_scale)
        need(code == {
            'code': f'0x{n:X}', 'coding_resistor_ohms': resistance, 'center_raw': center,
            'min_inclusive': lower, 'max_exclusive': upper,
            'center_fraction': str(Fraction(center, raw_scale)),
            'min_fraction': str(lower_ratio), 'max_fraction': str(upper_ratio),
            'status': status,
            'assignment': assignment, 'channels': channels, 'presence_sensing': sensing,
            'preset_cv_presence_required': True if channels is not None else None,
            'preset_cv_presence_qualified': False if channels is not None else None},
            f'Frontend code 0x{n:X}: permanent window or explicit profile/capabilities changed')
        need(bands['low_rail_invalid']['max_exclusive'] <= lower < upper <= bands['high_rail_invalid']['min_inclusive'],
             f'Frontend code 0x{n:X}: acceptance window intrudes into an invalid rail band')
        if n:
            need(codes[n - 1]['max_exclusive'] < code['min_inclusive'],
                 'Frontend bands must not overlap or eliminate their invalid guard gaps')
        coding_min, coding_max = resistance * (1 - coding_tol), resistance * (1 + coding_tol)
        corner_min = coding_min / (coding_min + pull_up * (1 + pull_up_tol))
        corner_max = coding_max / (coding_max + pull_up * (1 - pull_up_tol))
        need(lower_ratio < corner_min - sample_error < corner_max + sample_error < upper_ratio,
             f'Frontend code 0x{n:X}: resistor and measurement error exceed the acceptance window')


def markdown_table(headers, rows):
    table_rows = [headers, ['---'] * len(headers), *rows]
    widths = [max(map(len, column)) for column in zip(*table_rows)]
    return '\n'.join(
        '| ' + ' | '.join(cell.ljust(width) for cell, width in zip(row, widths)) + ' |'
        for row in table_rows
    )


def frontend_id_table(data):
    bands = data['architecture']['frontend_variant']['code_bands']
    raw_scale = bands['normalization_denominator']
    divider = bands['divider']
    example_scale = 1 << divider['comparison_bits']
    rows = []
    for code in bands['codes']:
        resistance = code['coding_resistor_ohms']
        nominal = f"{100 * resistance / (resistance + divider['pull_up_ohms']):.4f}".rstrip('0').rstrip('.')
        part = f'{resistance} Ω' if resistance < 1000 else f'{resistance / 1000:g} kΩ'
        if code['status'] == 'retired':
            assignment = f"Retired `{code['assignment']}` study; unsupported"
        elif code['status'] == 'reserved':
            assignment = 'Reserved; unassigned'
        elif code['channels'] is None or code['presence_sensing'] is None:
            assignment = f"`{code['assignment']}`; capabilities TBD; no automatic profile enablement"
        else:
            channel_label = 'channel' if code['channels'] == 1 else 'channels'
            assignment = (f"`{code['assignment']}`; {code['channels']} {channel_label}; PRESET presence required, unqualified; "
                          'future MIDI sensing unqualified')
        lower, upper = code['min_inclusive'], code['max_exclusive']
        accepted = f"`[{code['min_fraction']}, {code['max_fraction']})`"
        libdaisy = f'`[{lower}, {upper})`'
        example = f'`[{lower * example_scale // raw_scale}, {upper * example_scale // raw_scale})`'
        rows.append((f"`{code['code']}`", part, f'{nominal}%', accepted, libdaisy, example, assignment))
    return markdown_table(('Code', 'Coding resistor', 'Nominal (% Vref)', 'Accepted V_ID / V_REF',
                           'libDaisy sample (16-bit)', '10-bit example', 'Assignment'), rows)


def table(data):
    gpio = []
    for r in sorted(data['gpio'], key=lambda r: r['physical']):
        adc = f"{r['analog']} / {r['adc_index']}" if r['analog'] else '—'
        old = r['pedal_function'] or 'Unassigned'
        if r['pedal_net']: old += f" ({r['pedal_net']})"
        irq = f"EXTI{r['exti']}" if r['exti'] is not None else '—'
        allocation = f"{r['function']} (`{r['net'] or 'unassigned'}`)"
        gpio.append((str(r['physical']), r['logical'], r['mcu'], adc, old, allocation, r['status'], irq))
    fixed = [(str(r['physical']), f"`{r['net']}`", r['function'], r['direction'])
             for r in sorted(data['fixed'], key=lambda r: r['physical'])]
    return '\n\n'.join((
        markdown_table(
            ('Header', 'Daisy', 'MCU', 'ADC alias / array index', 'Original pedal', 'Eurorack allocation', 'Status', 'IRQ'),
            gpio,
        ),
        markdown_table(('Header', 'Fixed connection', 'Function', 'Direction'), fixed),
    ))


def self_test(data, source):
    cases = {}
    def case(name):
        cases[name] = copy.deepcopy(data)
        return cases[name]
    case('duplicate physical')['gpio'][0]['physical'] = data['gpio'][1]['physical']
    case('unavailable ADC')['gpio'][15]['analog'] = 'A12'
    bad = case('unassigned SPI-preferred spare moves to another GPIO')
    for field in ['net', 'function', 'role', 'direction', 'status']:
        bad['gpio'][0][field], bad['gpio'][1][field] = bad['gpio'][1][field], bad['gpio'][0][field]
    case('released SD bus net silently returns')['gpio'][1]['net'] = 'SDMMC_D3'
    case('spare GPIO driven as output')['gpio'][1]['direction'] = 'digital_out'
    case('spare ADC capability is mislabeled')['architecture']['spare_adc_aliases'] = ['A8']
    case('deferred SD initializes a driver')['architecture']['sd_expansion']['driver_initialization'] = 'enabled'
    case('deferred SD regains connector contacts')['architecture']['sd_expansion']['reserved_interboard_contacts'] = 7
    bad = case('encoder phase pins swapped')
    bad['gpio'][3]['net'], bad['gpio'][4]['net'] = bad['gpio'][4]['net'], bad['gpio'][3]['net']
    case('encoder push driven as output')['gpio'][5]['direction'] = 'digital_out'
    case('encoder selector replaces parameter pot-CV contract')['architecture']['preset_selector']['existing_parameter_pot_cv_contract'] = 'replaced'
    case('encoder selector invents qualified presence')['architecture']['preset_selector']['cv_presence_qualified'] = True
    case('encoder required phase becomes optional')['gpio'][3]['status'] = 'reserved'
    case('required PRESET presence becomes optional')['gpio'][26]['status'] = 'reserved'
    case('PRESET ADC is incorrectly released')['gpio'][21].update(role='spare', status='spare', direction='unassigned', net=None, analog=None, adc_index=None)
    case('PRESET potentiometer returns')['architecture']['preset_pot_present'] = True
    case('selector silently enables firmware')['architecture']['preset_selector']['firmware_enabled'] = True
    case('selector silently picks an encoder part')['architecture']['preset_selector']['part_selected'] = True
    case('selector adds REC gesture')['architecture']['preset_selector']['recovery_binding'] = 'preset_push'
    case('no-active CV unplug loads without fresh push')['architecture']['preset_selector']['cv_unplug']['without_active_preset']['load'] = 'automatic_load'
    case('turning encoder immediately loads a preset')['architecture']['preset_selector']['manual_behavior']['turn'] = 'request_preset'
    case('short push requests active instead of browsed candidate')['architecture']['preset_selector']['manual_behavior']['short_push'] = 'request_active_preset'
    case('manual gesture policy overrides patched CV')['architecture']['preset_selector']['manual_behavior']['scope'] = 'all_source_states'
    case('CV-patched encoder turn changes candidate')['architecture']['preset_selector']['encoder_while_cv_patched']['turn'] = 'browse'
    case('CV-patched push requests a preset')['architecture']['preset_selector']['encoder_while_cv_patched']['push'] = 'request_candidate'
    case('CV-patched display hides CV selection')['architecture']['preset_selector']['encoder_while_cv_patched']['display'] = 'manual_candidate'
    case('CV-patched gestures are queued')['architecture']['preset_selector']['encoder_while_cv_patched']['queue_gestures'] = True
    case('CV-patched encoder edits hidden manual candidate')['architecture']['preset_selector']['encoder_while_cv_patched']['update_hidden_manual_candidate'] = True
    case('unpatched startup forgets last successful manual identity')['architecture']['preset_selector']['startup']['cv_unpatched'] = 'always_slot1'
    case('patched startup restores saved manual instead of live CV')['architecture']['preset_selector']['startup']['cv_patched'] = 'restore_manual'
    case('startup missing saved identity defaults to display0')['architecture']['preset_selector']['startup']['without_valid_saved_identity']['display_slot'] = 0
    case('startup missing saved identity defaults to stableID1')['architecture']['preset_selector']['startup']['without_valid_saved_identity']['stable_id'] = 1
    case('saved preset load failure silently searches a different slot')['architecture']['preset_selector']['startup']['preset_load_failure'] = 'search_first_loadable_slot'
    case('CV unplug reloads remembered manual preset')['architecture']['preset_selector']['cv_unplug']['with_active_preset'] = 'reload_manual'
    case('CV request publishes after unplug')['architecture']['preset_selector']['cv_unplug']['unpublished_cv_requests'] = 'allow_to_publish'
    case('persistence remembers requested rather than activated manual preset')['architecture']['preset_selector']['persistence']['update_only_after'] = 'manual_request'
    for event in ['cv_activation', 'encoder_turn', 'manual_request_before_success', 'failed_request', 'superseded_request', 'cv_unplug_retention']:
        case(f'persistence writes {event}')['architecture']['preset_selector']['persistence']['excluded_events'].remove(event)
    case('persistence backend selected incidentally')['architecture']['preset_selector']['persistence']['backend'] = 'qspi_persistent_storage'
    case('persistence claims a flash area')['architecture']['preset_selector']['persistence']['storage_area_reserved'] = True
    case('persistence adds hardware')['architecture']['preset_selector']['persistence']['new_hardware_reserved'] = True
    case('persistence silently promises immediate durability')['architecture']['preset_selector']['persistence']['power_loss_window'] = 'zero'
    case('CV unplug seeds browse from old manual instead of committed active')['architecture']['preset_selector']['cv_unplug']['active_candidate_seed'] = 'old_manual_identity'
    case('CV unplug preserves stale browse candidate')['architecture']['preset_selector']['cv_unplug']['discard_old_browse_candidate'] = False
    case('no-active CV unplug guesses an audio route')['architecture']['preset_selector']['cv_unplug']['without_active_preset']['audio'] = 'process_candidate'
    case('no-active CV unplug seeds browse from failed CV request')['architecture']['preset_selector']['cv_unplug']['without_active_preset']['candidate'] = 'latest_cv_request'
    case('clockwise encoder movement decrements')['architecture']['preset_selector']['manual_behavior']['scroll']['clockwise'] = 'decrement_one_per_detent'
    case('encoder scroll wraps at endpoints')['architecture']['preset_selector']['manual_behavior']['scroll']['wrap'] = True
    case('encoder scroll adopts acceleration in v1')['architecture']['preset_selector']['manual_behavior']['scroll']['acceleration'] = True
    case('encoder scroll skips slots per detent')['architecture']['preset_selector']['manual_behavior']['scroll']['clockwise'] = 'increment_two_per_detent'
    case('same-active confirmation reloads processing')['architecture']['preset_selector']['manual_behavior']['same_active_push']['reload'] = True
    case('same-active confirmation leaves different request pending')['architecture']['preset_selector']['manual_behavior']['same_active_push']['cancel_different_pending_request'] = False
    case('same-active confirmation fails to remember manual identity')['architecture']['preset_selector']['manual_behavior']['same_active_push']['update_remembered_manual_identity'] = False
    case('same-active confirmation cannot be persisted')['architecture']['preset_selector']['manual_behavior']['same_active_push']['persistence_eligible'] = False
    case('one physical push dispatches twice')['architecture']['preset_selector']['manual_behavior']['button_gestures']['max_actions_per_physical_push'] = 2
    case('long push adopts cancel in v1')['architecture']['preset_selector']['manual_behavior']['button_gestures']['long_push_extra_action'] = 'cancel_browse'
    case('double push adopts an extra action in v1')['architecture']['preset_selector']['manual_behavior']['button_gestures']['double_push_extra_action'] = 'load_slot1'
    case('held push repeats requests')['architecture']['preset_selector']['manual_behavior']['button_gestures']['hold_repeat'] = True
    case('accepted manual UX returns to undecided')['architecture']['preset_selector']['open_ux'] = ['browse_confirm']
    case('selector loses patched zero detection')['architecture']['preset_selector']['cv_presence']['patched_zero_detection_required'] = False
    case('selector has 64 rather than 61 supported slots')['architecture']['preset_selector']['supported_slots'] = 64
    case('preset CV has 61 bins without endpoint centers')['architecture']['preset_selector']['cv_mapping']['steps_per_volt'] = 61 / 5
    case('preset CV zero selects display zero')['architecture']['preset_selector']['cv_mapping']['display_min'] = 0
    case('preset CV five volts excludes slot61')['architecture']['preset_selector']['cv_mapping']['stable_id_max'] = 59
    case('preset CV rescales to populated slots')['architecture']['preset_selector']['cv_mapping']['population_mapping'] = 'rescale_to_populated'
    case('preset CV overrange wraps')['architecture']['preset_selector']['cv_mapping']['above_range'] = 'wrap_first_slot'
    case('preset CV underrange selects last')['architecture']['preset_selector']['cv_mapping']['below_range'] = 'clamp_last_slot'
    case('preset CV loses nominal center convention')['architecture']['preset_selector']['cv_mapping']['center_voltage_formula'] = '(stable_slot_id+0.5)/12'
    case('required PRESET connector contact disappears')['architecture']['presence_interface']['required_interboard_contacts'] = 0
    case('mono profile omits required PRESET sensing')['architecture']['frontend_variant']['code_bands']['codes'][1]['preset_cv_presence_required'] = False
    case('stereo profile claims PRESET sensing qualified')['architecture']['frontend_variant']['code_bands']['codes'][2]['preset_cv_presence_qualified'] = True
    case('dev profile invents required PRESET sensing')['architecture']['frontend_variant']['code_bands']['codes'][0]['preset_cv_presence_required'] = True
    case('preferred SPI clock steals encoder pin')['architecture']['preferred_spi_expansion']['signal_pins']['sclk'] = 'D3'
    case('SPI CS steals bypass')['architecture']['preferred_spi_expansion']['signal_pins']['software_cs'] = 'D23'
    case('preferred SPI claims peripheral reservation')['architecture']['preferred_spi_expansion']['peripheral_reserved'] = True
    case('internal GPIO exposure loses interboard route')['architecture']['preferred_spi_expansion']['reserved_interboard_routes'] = 3
    case('internal GPIO exposure loses dedicated contact')['architecture']['preferred_spi_expansion']['reserved_interboard_contacts'] = 3
    case('internal GPIO exposure alias uses wrong pad')['architecture']['preferred_spi_expansion']['interboard_interface']['exposure_nets']['EXP_GPIO_D1'] = 'D2'
    case('internal GPIO exposure becomes external user port')['architecture']['preferred_spi_expansion']['interboard_interface']['external_user_port'] = True
    case('internal GPIO exposure promises power contact')['architecture']['preferred_spi_expansion']['interboard_interface']['power_contacts'] = 1
    case('internal GPIO exposure promises power budget')['architecture']['preferred_spi_expansion']['interboard_interface']['power_budget_ma'] = 10
    case('internal GPIO exposure loses ground return')['architecture']['preferred_spi_expansion']['interboard_interface']['ground_return'] = None
    case('internal GPIO exposure assumes hot mating')['architecture']['preferred_spi_expansion']['interboard_interface']['mating'] = 'hot_swap'
    case('optional local expansion header becomes required')['architecture']['preferred_spi_expansion']['optional_local_access']['required'] = True
    case('optional local expansion header promises power')['architecture']['preferred_spi_expansion']['optional_local_access']['power_contacts'] = 1
    case('optional local expansion header loses ground')['architecture']['preferred_spi_expansion']['optional_local_access']['ground_contacts'] = 1
    case('optional local expansion header takes required space')['architecture']['preferred_spi_expansion']['optional_local_access']['eligibility'] = 'reserve_required_space'
    case('preferred SPI claims a device')['architecture']['preferred_spi_expansion']['device_reserved'] = True
    case('claim MIDI TX')['gpio'][13]['net'] = 'MIDI_TX_EXP'
    case('wrong ground pin')['fixed'][-1]['net'] = 'PG3'
    case('presence PB4 steals EXTI4')['gpio'][9]['exti'] = 4
    case('duplicate ADC index')['gpio'][15]['adc_index'] = 6
    case('DFM-only GPIO')['gpio'][30]['logical'] = 'D31'
    case('presence GPIO driven as output')['gpio'][0]['direction'] = 'digital_out'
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
    case('frontend ID claims wrong ADC alias')['gpio'][22]['analog'] = 'A8'
    case('processor ID steals runtime software CS')['architecture']['processor_boot_identity']['logical'] = 'D6'
    case('processor ID uses a continuous scan')['architecture']['processor_boot_identity']['sampling'] = 'continuous'
    case('frontend ID steals preset ADC slot')['gpio'][22]['adc_index'] = 6
    case('frontend ID switches profiles during live audio')['architecture']['frontend_variant']['adc_scan_after_latch'] = 'reselect_profile'
    case('frontend ID lacks guard bands')['architecture']['frontend_variant']['guard_bands_required'] = False
    case('frontend ID accepts rail fault as mono')['architecture']['frontend_variant']['near_zero'] = 'mono'
    bad = case('swapped future presence GPIOs')
    bad['gpio'][0]['net'], bad['gpio'][7]['net'] = bad['gpio'][7]['net'], bad['gpio'][0]['net']
    case('missing future presence connector contact')['architecture']['presence_interface']['reserved_interboard_contacts'] = 7
    case('v1 depends on future presence hardware')['architecture']['presence_interface']['hardware_normaling_independent'] = False
    case('variant ID enables unqualified sensing')['architecture']['presence_interface']['capability_source'] = 'any_detected_frontend'
    bad = case('frontend ID accepted edges overlap')
    bad['architecture']['frontend_variant']['code_bands']['codes'][0]['max_exclusive'] = 5121
    bad = case('frontend ID uses a series sum instead of an E24 resistor')
    bad['architecture']['frontend_variant']['code_bands']['codes'][3]['coding_resistor_ohms'] = 2800
    bad = case('reserved frontend band reverts to an evenly spaced window')
    bad['architecture']['frontend_variant']['code_bands']['codes'][5].update(
        center_raw=22528, min_inclusive=21504, max_exclusive=23552,
        center_fraction='11/32', min_fraction='21/64', max_fraction='23/64')
    bad = case('reserved frontend bands share a voltage')
    bad_bands = bad['architecture']['frontend_variant']['code_bands']['codes']
    bad_bands[8].update(bad_bands[7], code='0x8')
    case('frontend ID changes code identity')['architecture']['frontend_variant']['code_bands']['codes'][0]['code'] = '0x2'
    case('known frontend wrongly enables sensing')['architecture']['frontend_variant']['code_bands']['codes'][1]['presence_sensing'] = True
    case('reserved frontend acquires a default')['architecture']['frontend_variant']['code_bands']['codes'][6]['assignment'] = 'mono_v1'
    case('retired band reused for an active identity')['architecture']['frontend_variant']['code_bands']['codes'][3]['assignment'] = 'mono_v1'
    case('retired Stereo study gets an active profile')['architecture']['frontend_variant']['code_bands']['codes'][4]['status'] = 'assigned'
    case('retired Mono study claims qualified PRESET sensing')['architecture']['frontend_variant']['code_bands']['codes'][3]['preset_cv_presence_qualified'] = True
    case('retired Stereo band changes its coding resistor')['architecture']['frontend_variant']['code_bands']['codes'][4]['coding_resistor_ohms'] = 4300
    case('dev frontend invents channel count')['architecture']['frontend_variant']['code_bands']['codes'][0]['channels'] = 2
    case('dev frontend invents sensing capability')['architecture']['frontend_variant']['code_bands']['codes'][0]['presence_sensing'] = True
    case('Dev v2 reuses the Dev v1 identity')['architecture']['frontend_variant']['code_bands']['codes'][5]['assignment'] = 'dev_v1'
    case('Dev v2 claims qualified PRESET sensing')['architecture']['frontend_variant']['code_bands']['codes'][5]['preset_cv_presence_qualified'] = True
    bad = case('mono and stereo IDs retain superseded assignments')
    for n, (assignment, channels) in enumerate([('mono_v1', 1), ('stereo_v1', 2)]):
        bad['architecture']['frontend_variant']['code_bands']['codes'][n].update(assignment=assignment, channels=channels, presence_sensing=False)
    case('frontend normalization uses 65535')['architecture']['frontend_variant']['code_bands']['normalization_denominator'] = 65535
    for name, changed in cases.items():
        try: validate(changed, source)
        except ValueError: continue
        raise ValueError(f'Negative self-test was incorrectly accepted: {name}')
    print(f'PASS: {len(cases)} deliberate resource errors rejected', file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allocation', type=Path, default=MODEL)
    output = parser.add_mutually_exclusive_group()
    output.add_argument('--table', action='store_true', help='Print stable GPIO Markdown tables')
    output.add_argument('--frontend-id-table', action='store_true', help='Print permanent frontend ID code bands')
    parser.add_argument('--check', action='store_true', help='Check generated GPIO and frontend ID documentation tables')
    parser.add_argument('--self-test', action='store_true', help='Reject deliberate collision/mapping mistakes')
    args = parser.parse_args()
    try:
        data = json.loads(args.allocation.read_text())
        source = source_contract(data['evidence']['pedal_reference_commit']); validate(data, source)
        if args.self_test: self_test(data, source)
        rendered = table(data)
        if args.check:
            for name, start, end, expected, flag in [
                ('interfaces.md', START, END, rendered, '--table'),
                ('frontend-identification.md', BANDS_START, BANDS_END, frontend_id_table(data), '--frontend-id-table')]:
                doc = (ROOT / 'docs/eurorack' / name).read_text()
                need(doc.count(start) == doc.count(end) == 1, f'{name}: missing/duplicate table markers')
                actual = doc.split(start, 1)[1].split(end, 1)[0].strip()
                need(actual == expected, f'{name}: table differs; regenerate with {flag}')
        if args.table: print(rendered)
        elif args.frontend_id_table: print(frontend_id_table(data))
        else: print('PASS: 31 GPIOs / 9 fixed pins; 8 ADC paths (6 parameters + PRESET CV + frontend ID); 18 required + 9 reserved + 4 spare; source contract checked')
        return 0
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
