#!/usr/bin/env python3
"""
Agent 3: UI Data Builder
Reads validated JSON files, generates public/data/ structure for the PWA.
Output: /public/data/manufacturers.json
        /public/data/{manufacturer}/{equipment_type}.json
"""

import json
import os
import sys
import argparse
import shutil


def build_public_data(validated_dir, output_dir):
    """Read all validated files and build the public data structure."""
    if not os.path.isdir(validated_dir):
        print(f"ERROR: Validated directory not found: {validated_dir}")
        sys.exit(1)

    # Clear and recreate output
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir, exist_ok=True)

    # Collect all validated files
    validated_files = sorted([
        f for f in os.listdir(validated_dir) if f.endswith('.json')
    ])

    if not validated_files:
        print(f"ERROR: No validated files in {validated_dir}")
        sys.exit(1)

    # Build manufacturer index
    manufacturers = {}

    for vf in validated_files:
        filepath = os.path.join(validated_dir, vf)
        with open(filepath, 'r') as f:
            data = json.load(f)

        slug = data['manufacturer_slug']
        mfr_name = data['manufacturer']
        brand_family = data.get('brand_family', [mfr_name])

        if slug not in manufacturers:
            manufacturers[slug] = {
                'name': mfr_name,
                'slug': slug,
                'brand_family': brand_family,
                'equipment_types': [],
                'total_codes': 0,
            }

        # Process equipment types
        for et in data['equipment_types']:
            # Count codes across all series
            et_code_count = sum(
                len(s.get('error_codes', []))
                for s in et.get('series', [])
            )

            # Add to manufacturer index
            existing_et = next(
                (x for x in manufacturers[slug]['equipment_types'] if x['type'] == et['type']),
                None
            )
            if existing_et:
                existing_et['series_count'] += len(et.get('series', []))
                existing_et['code_count'] += et_code_count
            else:
                manufacturers[slug]['equipment_types'].append({
                    'type': et['type'],
                    'type_display': et['type_display'],
                    'series_count': len(et.get('series', [])),
                    'code_count': et_code_count,
                })

            manufacturers[slug]['total_codes'] += et_code_count

            # Write per-equipment-type JSON to public/data/{slug}/
            mfr_dir = os.path.join(output_dir, slug)
            os.makedirs(mfr_dir, exist_ok=True)

            et_file = os.path.join(mfr_dir, f"{et['type']}.json")

            # If file exists, merge series
            if os.path.exists(et_file):
                with open(et_file, 'r') as ef:
                    existing = json.load(ef)
                existing['equipment_types'][0]['series'].extend(et['series'])
                data_to_write = existing
            else:
                data_to_write = {
                    'manufacturer': mfr_name,
                    'manufacturer_slug': slug,
                    'brand_family': brand_family,
                    'last_updated': data['last_updated'],
                    'equipment_types': [et]
                }

            with open(et_file, 'w') as ef:
                json.dump(data_to_write, ef, indent=2)
            print(f"  Built: {et_file}")

    # Filter out manufacturers with 0 codes (Rule B-003)
    mfr_list = [m for m in manufacturers.values() if m['total_codes'] > 0]
    # Filter out equipment types with 0 codes
    for m in mfr_list:
        m['equipment_types'] = [et for et in m['equipment_types'] if et['code_count'] > 0]

    # Sort alphabetically
    mfr_list.sort(key=lambda m: m['name'])

    # Write manufacturers.json
    index = {
        'version': '1.0',
        'manufacturers': mfr_list,
    }
    index_path = os.path.join(output_dir, 'manufacturers.json')
    with open(index_path, 'w') as f:
        json.dump(index, f, indent=2)
    print(f"  Built: {index_path}")

    return mfr_list


def main():
    parser = argparse.ArgumentParser(description='Agent 3: UI Data Builder')
    parser.add_argument('--data-dir', required=True, help='Validated data directory')
    args = parser.parse_args()

    project_root = os.path.dirname(os.path.dirname(__file__))
    output_dir = os.path.join(project_root, 'public', 'data')

    print(f"Agent 3: Building public data from {args.data_dir}")

    mfr_list = build_public_data(args.data_dir, output_dir)

    total_mfrs = len(mfr_list)
    total_codes = sum(m['total_codes'] for m in mfr_list)

    print(f"\nAgent 3 Complete:")
    print(f"  Manufacturers: {total_mfrs}")
    print(f"  Total codes: {total_codes}")
    for m in mfr_list:
        print(f"    {m['name']}: {m['total_codes']} codes across {len(m['equipment_types'])} equipment type(s)")


if __name__ == '__main__':
    main()
