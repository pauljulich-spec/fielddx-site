#!/usr/bin/env python3
"""
Agent 1: Data Extractor
Reads source JSON/CSV/Excel files and normalizes to canonical schema.
Output: /data/normalized/{manufacturer_slug}_{equipment_type}.json
"""

import json
import os
import re
import sys
import argparse
from datetime import date

# Artifact patterns to reject (Section 9.2)
ARTIFACT_PATTERNS = [
    re.compile(r'^[A-Z]{2,4}\d[A-Z]\d[A-Z]\d$'),  # Column header artifacts
    re.compile(r'^[A-Z]$'),                           # Single character
    re.compile(r'\(cid:'),                             # PDF extraction artifact
]

CODE_TYPE_DETECT = {
    'flash': 'LED_BLINK',
    'blink': 'LED_BLINK',
    'amber': 'LED_BLINK_COLOR',
    'red': 'LED_BLINK_COLOR',
    'green': 'LED_BLINK_COLOR',
    'digit': 'DIGIT_2',
    'steady': 'LED_BLINK_COLOR',
}


def is_artifact(code_display):
    """Check if a code value matches known artifact patterns."""
    for pattern in ARTIFACT_PATTERNS:
        if pattern.search(code_display):
            return True
    return False


def detect_code_type(code_display, explicit_type=None):
    """Auto-detect code type from display string."""
    if explicit_type:
        return explicit_type
    lower = code_display.lower()
    for keyword, ctype in CODE_TYPE_DETECT.items():
        if keyword in lower:
            return ctype
    return 'LED_BLINK_SIMPLE'


def normalize_source_json(source_path, manufacturer_slug):
    """Read a source JSON file and normalize to canonical schema."""
    with open(source_path, 'r') as f:
        source = json.load(f)

    manufacturer = source.get('manufacturer', manufacturer_slug.title())
    brand_family = source.get('brand_family', [manufacturer])
    equipment_type = source.get('equipment_type', 'gas_furnace')
    series_id = source.get('series_id', f'{manufacturer_slug.upper()}_UNKNOWN')
    series_name = source.get('series_name', series_id)
    platform_notes = source.get('platform_notes', '')
    code_type = source.get('code_type', 'LED_BLINK_SIMPLE')
    applicable_models = source.get('applicable_models', [])
    applicable_brand_variants = source.get('applicable_brand_variants', [])
    source_doc = source.get('source_doc', '')
    source_doc_number = source.get('source_doc_number', '')

    error_codes = []
    rejected = []

    for code in source.get('codes', []):
        code_display = code.get('code_display', '')

        # Artifact detection
        if is_artifact(code_display):
            rejected.append({
                'code_display': code_display,
                'reason': 'Artifact pattern match'
            })
            continue

        # Check for Active Alarm Menu without code number
        desc = code.get('description', '')
        if 'Active Alarm Menu' in desc and not re.search(r'\d', code_display):
            rejected.append({
                'code_display': code_display,
                'reason': 'Active Alarm Menu without code number'
            })
            continue

        # Determine DSF status
        has_source_doc = bool(source_doc or code.get('source_doc', ''))
        has_source_page = bool(code.get('source_page', ''))
        if has_source_doc and has_source_page:
            dsf_status = 'VERIFIED'
        elif has_source_doc:
            dsf_status = 'PARTIAL'
        else:
            dsf_status = 'PENDING'

        detected_type = detect_code_type(code_display, code_type)

        error_codes.append({
            'code_id': f"{series_id}_{re.sub(r'[^A-Z0-9]', '', code_display.upper())}",
            'code_display': code_display,
            'code_type': detected_type,
            'description': desc,
            'severity': code.get('severity', 'ALERT_NO_LOCKOUT'),
            'probable_causes': code.get('probable_causes', []),
            'corrective_actions': code.get('corrective_actions', []),
            'reset_method': code.get('reset_method', ''),
            'safety_flags': code.get('safety_flags', []),
            'dsf_status': dsf_status,
            'source_doc': code.get('source_doc', source_doc),
            'source_doc_number': code.get('source_doc_number', source_doc_number),
            'source_page': code.get('source_page', '')
        })

    normalized = {
        'manufacturer': manufacturer,
        'manufacturer_slug': manufacturer_slug,
        'brand_family': brand_family,
        'last_updated': str(date.today()),
        'equipment_types': [
            {
                'type': equipment_type,
                'type_display': equipment_type.replace('_', ' ').title(),
                'series': [
                    {
                        'series_id': series_id,
                        'series_name': series_name,
                        'platform_notes': platform_notes,
                        'code_type': code_type,
                        'applicable_models': applicable_models,
                        'applicable_brand_variants': applicable_brand_variants,
                        'error_codes': error_codes
                    }
                ]
            }
        ]
    }

    return normalized, rejected


def merge_normalized(existing, new_data):
    """Merge new series data into existing normalized manufacturer file."""
    for new_et in new_data['equipment_types']:
        found_et = False
        for ex_et in existing['equipment_types']:
            if ex_et['type'] == new_et['type']:
                found_et = True
                for new_series in new_et['series']:
                    found_series = False
                    for i, ex_series in enumerate(ex_et['series']):
                        if ex_series['series_id'] == new_series['series_id']:
                            ex_et['series'][i] = new_series
                            found_series = True
                            break
                    if not found_series:
                        ex_et['series'].append(new_series)
                break
        if not found_et:
            existing['equipment_types'].append(new_et)
    existing['last_updated'] = str(date.today())
    return existing


def main():
    parser = argparse.ArgumentParser(description='Agent 1: Data Extractor')
    parser.add_argument('--manufacturer', required=True, help='Manufacturer slug (e.g., york)')
    parser.add_argument('--source', required=True, help='Source directory path')
    args = parser.parse_args()

    source_dir = args.source
    manufacturer_slug = args.manufacturer.lower()

    if not os.path.isdir(source_dir):
        print(f"ERROR: Source directory not found: {source_dir}")
        sys.exit(1)

    # Find all source files
    source_files = []
    for f in os.listdir(source_dir):
        if f.endswith('.json'):
            source_files.append(os.path.join(source_dir, f))

    if not source_files:
        print(f"ERROR: No source files found in {source_dir}")
        sys.exit(1)

    print(f"Agent 1: Processing {len(source_files)} source file(s) for '{manufacturer_slug}'")

    all_rejected = []
    merged = None

    for sf in sorted(source_files):
        print(f"  Extracting: {os.path.basename(sf)}")
        normalized, rejected = normalize_source_json(sf, manufacturer_slug)
        all_rejected.extend(rejected)

        if merged is None:
            merged = normalized
        else:
            merged = merge_normalized(merged, normalized)

    # Count totals
    total_codes = 0
    for et in merged['equipment_types']:
        for series in et['series']:
            total_codes += len(series['error_codes'])

    # Write output
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'normalized')
    os.makedirs(output_dir, exist_ok=True)

    # Build output filename from equipment types present
    for et in merged['equipment_types']:
        output_file = os.path.join(output_dir, f"{manufacturer_slug}_{et['type']}.json")
        output_data = {
            'manufacturer': merged['manufacturer'],
            'manufacturer_slug': merged['manufacturer_slug'],
            'brand_family': merged['brand_family'],
            'last_updated': merged['last_updated'],
            'equipment_types': [et]
        }
        with open(output_file, 'w') as f:
            json.dump(output_data, f, indent=2)
        print(f"  Written: {output_file}")

    print(f"\nAgent 1 Complete:")
    print(f"  Total codes extracted: {total_codes}")
    print(f"  Artifacts rejected: {len(all_rejected)}")
    for r in all_rejected:
        print(f"    - {r['code_display']}: {r['reason']}")


if __name__ == '__main__':
    main()
