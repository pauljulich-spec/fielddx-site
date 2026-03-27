#!/usr/bin/env python3
"""
Agent 2: Data Validator
Reads normalized JSON, runs DSF checks, writes validated output + QA report.
Output: /data/validated/{manufacturer}_codes.json
        /data/qa/QA_REPORT_{manufacturer}.md
"""

import json
import os
import sys
import argparse
from datetime import date

REQUIRED_CODE_FIELDS = [
    'code_id', 'code_display', 'code_type', 'description', 'severity',
    'probable_causes', 'corrective_actions', 'dsf_status',
    'source_doc', 'source_doc_number', 'source_page'
]

VALID_SEVERITIES = [
    'HARD_LOCKOUT', 'SOFT_LOCKOUT', 'ALERT_NO_LOCKOUT', 'CONTINUOUS_OPERATION'
]

VALID_DSF_STATUSES = ['VERIFIED', 'PARTIAL', 'PENDING', 'FABRICATED_SUSPECT']

# 275 words ≈ 37 seconds reading time
FABRICATION_WORD_LIMIT = 275


def check_v001_schema(code):
    """V-001: Schema Compliance — all required fields present."""
    missing = [f for f in REQUIRED_CODE_FIELDS if f not in code]
    if missing:
        return False, f"Missing fields: {', '.join(missing)}"
    if not code['description']:
        return False, "Empty description"
    return True, None


def check_v002_dsf(code):
    """V-002: DSF Assessment — evaluate source fidelity."""
    has_doc = bool(code.get('source_doc'))
    has_page = bool(code.get('source_page'))
    word_count = len(code.get('description', '').split())

    if has_doc and has_page:
        return 'VERIFIED'
    elif has_doc and not has_page:
        return 'PARTIAL'
    elif word_count > FABRICATION_WORD_LIMIT:
        return 'FABRICATED_SUSPECT'
    else:
        return 'PENDING'


def check_v003_duplicates(codes):
    """V-003: Duplicate Detection — same code_display + description."""
    seen = {}
    duplicates = []
    for code in codes:
        key = (code['code_display'], code['description'])
        if key in seen:
            duplicates.append(code['code_id'])
        else:
            seen[key] = code['code_id']
    return duplicates


def check_v004_cross_series(all_series):
    """V-004: Cross-Series Contamination — same code in multiple series."""
    code_map = {}
    flags = []
    for series in all_series:
        for code in series.get('error_codes', []):
            key = (code['code_display'], code['description'])
            if key not in code_map:
                code_map[key] = []
            code_map[key].append(series['series_id'])

    for key, series_ids in code_map.items():
        if len(series_ids) > 1:
            flags.append({
                'code_display': key[0],
                'series': series_ids,
                'note': 'Identical code in multiple series'
            })
    return flags


def check_v005_code_type_consistency(series):
    """V-005: All codes in a series must have same code_type."""
    types = set(c['code_type'] for c in series.get('error_codes', []))
    return len(types) <= 1, types


def check_v006_severity(code):
    """V-006: HARD_LOCKOUT codes must have reset_method."""
    if code.get('severity') == 'HARD_LOCKOUT':
        if not code.get('reset_method'):
            return False, "HARD_LOCKOUT without reset_method"
    return True, None


def validate(input_path):
    """Run all validation checks on a normalized file."""
    with open(input_path, 'r') as f:
        data = json.load(f)

    manufacturer = data['manufacturer']
    manufacturer_slug = data['manufacturer_slug']

    total_codes = 0
    validated_codes = 0
    rejected = []
    dsf_counts = {'VERIFIED': 0, 'PARTIAL': 0, 'PENDING': 0, 'FABRICATED_SUSPECT': 0}
    smr_flags = []
    all_series = []

    for et in data['equipment_types']:
        for series in et['series']:
            all_series.append(series)
            valid_codes = []

            # V-003: Duplicate check within series
            dupes = check_v003_duplicates(series['error_codes'])

            # V-005: Code type consistency
            type_ok, types = check_v005_code_type_consistency(series)
            if not type_ok:
                smr_flags.append(
                    f"{series['series_id']}: Mixed code types in series: {', '.join(types)}"
                )

            for code in series['error_codes']:
                total_codes += 1

                # V-001: Schema check
                schema_ok, schema_err = check_v001_schema(code)
                if not schema_ok:
                    rejected.append({
                        'code_id': code.get('code_id', 'UNKNOWN'),
                        'code_display': code.get('code_display', 'UNKNOWN'),
                        'reason': f"V-001: {schema_err}"
                    })
                    continue

                # V-002: DSF assessment
                dsf = check_v002_dsf(code)
                code['dsf_status'] = dsf
                dsf_counts[dsf] += 1

                if dsf == 'FABRICATED_SUSPECT':
                    rejected.append({
                        'code_id': code['code_id'],
                        'code_display': code['code_display'],
                        'reason': 'V-002: Exceeds 275-word limit with no source page (fabrication suspect)'
                    })
                    continue

                # V-003: Skip duplicates
                if code['code_id'] in dupes:
                    rejected.append({
                        'code_id': code['code_id'],
                        'code_display': code['code_display'],
                        'reason': 'V-003: Duplicate code'
                    })
                    continue

                # V-006: Severity completeness
                sev_ok, sev_err = check_v006_severity(code)
                if not sev_ok:
                    smr_flags.append(f"{code['code_id']}: {sev_err}")

                valid_codes.append(code)
                validated_codes += 1

            series['error_codes'] = valid_codes

    # V-004: Cross-series contamination
    cross = check_v004_cross_series(all_series)
    for c in cross:
        smr_flags.append(
            f"{c['code_display']}: Cross-series contamination suspected "
            f"({', '.join(c['series'])})"
        )

    # Calculate DSF score
    if validated_codes > 0:
        dsf_score = (dsf_counts['VERIFIED'] / validated_codes) * 100
    else:
        dsf_score = 0

    # Determine ship status
    if dsf_score >= 90:
        ship_status = 'SHIP'
        ship_icon = '✅'
    elif dsf_score >= 75:
        ship_status = 'REVIEW'
        ship_icon = '⚠️'
    elif dsf_score >= 50:
        ship_status = 'HOLD'
        ship_icon = '❌'
    else:
        ship_status = 'PURGE'
        ship_icon = '🔴'

    result = {
        'data': data,
        'stats': {
            'manufacturer': manufacturer,
            'manufacturer_slug': manufacturer_slug,
            'total_codes': total_codes,
            'validated_codes': validated_codes,
            'rejected_count': len(rejected),
            'dsf_counts': dsf_counts,
            'dsf_score': dsf_score,
            'ship_status': ship_status,
            'ship_icon': ship_icon,
        },
        'rejected': rejected,
        'smr_flags': smr_flags,
    }

    return result


def write_qa_report(result, output_dir):
    """Write QA report markdown file."""
    s = result['stats']
    os.makedirs(output_dir, exist_ok=True)
    report_path = os.path.join(output_dir, f"QA_REPORT_{s['manufacturer_slug']}.md")

    lines = [
        f"# QA Report — {s['manufacturer']}",
        f"Date: {date.today()}",
        f"Total codes extracted: {s['total_codes']}",
        f"Total codes validated: {s['validated_codes']}",
        f"Total codes rejected: {s['rejected_count']}",
        "",
        "## DSF Summary",
        f"VERIFIED: {s['dsf_counts']['VERIFIED']} ({s['dsf_counts']['VERIFIED']/max(s['validated_codes'],1)*100:.1f}%)",
        f"PARTIAL: {s['dsf_counts']['PARTIAL']} ({s['dsf_counts']['PARTIAL']/max(s['validated_codes'],1)*100:.1f}%)",
        f"PENDING: {s['dsf_counts']['PENDING']} ({s['dsf_counts']['PENDING']/max(s['validated_codes'],1)*100:.1f}%)",
        f"FABRICATED_SUSPECT: {s['dsf_counts']['FABRICATED_SUSPECT']}",
        "",
        f"## DSF Status: {s['ship_icon']} {s['ship_status']} ({s['dsf_score']:.1f}%)",
        "",
    ]

    if result['rejected']:
        lines.append("## Rejected Codes")
        for r in result['rejected']:
            lines.append(f"- {r['code_id']} / {r['code_display']} ({r['reason']})")
        lines.append("")

    if result['smr_flags']:
        lines.append("## Flags for SME Review")
        for f in result['smr_flags']:
            lines.append(f"- {f}")
        lines.append("")

    if not result['rejected'] and not result['smr_flags']:
        lines.append("## No Issues Found")
        lines.append("All codes passed validation checks.")
        lines.append("")

    with open(report_path, 'w') as f:
        f.write('\n'.join(lines))

    return report_path


def write_validated(data, output_dir):
    """Write validated JSON to output directory."""
    os.makedirs(output_dir, exist_ok=True)
    slug = data['manufacturer_slug']

    for et in data['equipment_types']:
        output_path = os.path.join(output_dir, f"{slug}_{et['type']}.json")
        output_data = {
            'manufacturer': data['manufacturer'],
            'manufacturer_slug': data['manufacturer_slug'],
            'brand_family': data['brand_family'],
            'last_updated': data['last_updated'],
            'equipment_types': [et]
        }
        with open(output_path, 'w') as f:
            json.dump(output_data, f, indent=2)
        print(f"  Validated: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Agent 2: Data Validator')
    parser.add_argument('--input', required=True, help='Normalized JSON file path')
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f"ERROR: Input file not found: {args.input}")
        sys.exit(1)

    print(f"Agent 2: Validating {args.input}")

    result = validate(args.input)
    s = result['stats']

    # Write QA report
    qa_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'qa')
    report_path = write_qa_report(result, qa_dir)
    print(f"  QA Report: {report_path}")

    # Write validated data
    validated_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'validated')
    write_validated(result['data'], validated_dir)

    print(f"\nAgent 2 Complete:")
    print(f"  Validated: {s['validated_codes']}/{s['total_codes']} codes")
    print(f"  DSF Score: {s['dsf_score']:.1f}% — {s['ship_icon']} {s['ship_status']}")
    print(f"  Rejected: {s['rejected_count']}")

    if s['ship_status'] in ('HOLD', 'PURGE'):
        print(f"\n  ⛔ DEPLOYMENT BLOCKED — DSF score below threshold")
        sys.exit(1)


if __name__ == '__main__':
    main()
