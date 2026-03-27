#!/usr/bin/env python3
"""
Agent 4: QA Verifier
Verifies the built app against validated data.
Output: /data/qa/DEPLOY_VERIFICATION.md
"""

import json
import os
import sys
import argparse
from datetime import date


def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)


def check(checks, check_id, description, passed, detail=""):
    checks.append({
        'id': check_id,
        'description': description,
        'passed': passed,
        'detail': detail,
    })
    status = 'PASS' if passed else 'FAIL'
    print(f"  [{status}] {check_id}: {description}")
    if detail and not passed:
        print(f"         {detail}")


def run_verification(public_dir, validated_dir, project_dir):
    """Run all V4 verification checks."""
    checks = []

    # Load manufacturers index
    mfr_path = os.path.join(public_dir, 'manufacturers.json')
    if not os.path.exists(mfr_path):
        print(f"FATAL: {mfr_path} not found")
        sys.exit(1)

    mfr_index = load_json(mfr_path)
    manufacturers = mfr_index.get('manufacturers', [])
    mfr_slugs = [m['slug'] for m in manufacturers]

    # V4-001: All Tier 1 manufacturers appear on Screen 1
    tier1 = ['york']  # Currently only York has validated data
    tier1_present = [t for t in tier1 if t in mfr_slugs]
    check(checks, 'V4-001',
          'Tier 1 manufacturers appear on Screen 1',
          len(tier1_present) == len(tier1),
          f"Present: {tier1_present}, Expected: {tier1}")

    # V4-002: York shows Gas Furnace in equipment types
    york = next((m for m in manufacturers if m['slug'] == 'york'), None)
    york_et_types = [et['type'] for et in york['equipment_types']] if york else []
    check(checks, 'V4-002',
          'York shows Gas Furnace in equipment types',
          'gas_furnace' in york_et_types,
          f"York equipment types: {york_et_types}")

    # V4-003: LP9C series tile appears under York → Gas Furnace
    york_gf_path = os.path.join(public_dir, 'york', 'gas_furnace.json')
    lp9c_found = False
    lp9c_code_count = 0
    if os.path.exists(york_gf_path):
        york_gf = load_json(york_gf_path)
        for et in york_gf.get('equipment_types', []):
            for s in et.get('series', []):
                if 'LP9C' in s.get('series_id', ''):
                    lp9c_found = True
                    lp9c_code_count = len(s.get('error_codes', []))
    check(checks, 'V4-003',
          'LP9C series tile appears under York → Gas Furnace',
          lp9c_found)

    # V4-004: LP9C series shows at minimum 8 fault codes
    check(checks, 'V4-004',
          'LP9C series has minimum 8 fault codes',
          lp9c_code_count >= 8,
          f"LP9C code count: {lp9c_code_count}")

    # V4-005: Code "2 Amber Flashes" is present with non-empty description
    amber2_found = False
    if os.path.exists(york_gf_path):
        york_gf = load_json(york_gf_path)
        for et in york_gf.get('equipment_types', []):
            for s in et.get('series', []):
                for c in s.get('error_codes', []):
                    if '2 Amber' in c.get('code_display', ''):
                        if c.get('description', ''):
                            amber2_found = True
    check(checks, 'V4-005',
          'Code "2 Amber Flashes" present with description',
          amber2_found)

    # V4-006: Navigation reaches code detail in exactly 4 taps
    # (Structural check: manufacturers → equipment → series → code detail)
    nav_depth = 0
    if manufacturers:
        nav_depth += 1  # Tap manufacturer
        if york and york.get('equipment_types'):
            nav_depth += 1  # Tap equipment type
            if lp9c_found:
                nav_depth += 1  # Series shows codes inline
                if lp9c_code_count > 0:
                    nav_depth += 1  # Tap code
    check(checks, 'V4-006',
          'Navigation reaches code detail in 4 taps',
          nav_depth == 4,
          f"Navigation depth: {nav_depth}")

    # V4-007: No flat code dump (series grouping enforced)
    # Check that all codes are within series objects, not at equipment type level
    flat_dump = False
    if os.path.exists(york_gf_path):
        york_gf = load_json(york_gf_path)
        for et in york_gf.get('equipment_types', []):
            if 'error_codes' in et:  # Codes at equipment level = flat dump
                flat_dump = True
    check(checks, 'V4-007',
          'No flat code list without series grouping',
          not flat_dump)

    # V4-008: App builds with no errors (checked by build success)
    dist_dir = os.path.join(project_dir, 'dist')
    dist_index = os.path.join(dist_dir, 'index.html')
    check(checks, 'V4-008',
          'App builds successfully (dist/index.html exists)',
          os.path.exists(dist_index))

    # V4-009: PWA installable (manifest + SW)
    manifest_exists = os.path.exists(os.path.join(dist_dir, 'manifest.webmanifest'))
    sw_exists = os.path.exists(os.path.join(dist_dir, 'sw.js'))
    check(checks, 'V4-009',
          'PWA installable (manifest + service worker)',
          manifest_exists and sw_exists,
          f"manifest: {manifest_exists}, sw: {sw_exists}")

    # V4-010: Code counts match between JSON and index
    counts_match = True
    mismatch_detail = []
    for mfr in manufacturers:
        idx_total = mfr['total_codes']
        actual_total = 0
        for et in mfr.get('equipment_types', []):
            et_path = os.path.join(public_dir, mfr['slug'], f"{et['type']}.json")
            if os.path.exists(et_path):
                et_data = load_json(et_path)
                for e in et_data.get('equipment_types', []):
                    for s in e.get('series', []):
                        actual_total += len(s.get('error_codes', []))
        if idx_total != actual_total:
            counts_match = False
            mismatch_detail.append(f"{mfr['name']}: index={idx_total}, actual={actual_total}")

    check(checks, 'V4-010',
          'Code counts match between index and data files',
          counts_match,
          '; '.join(mismatch_detail) if mismatch_detail else '')

    return checks


def write_report(checks, output_dir):
    """Write DEPLOY_VERIFICATION.md."""
    os.makedirs(output_dir, exist_ok=True)
    report_path = os.path.join(output_dir, 'DEPLOY_VERIFICATION.md')

    passed = sum(1 for c in checks if c['passed'])
    total = len(checks)
    all_pass = passed == total

    lines = [
        "# Deploy Verification Report",
        f"Date: {date.today()}",
        f"Result: {'PASS — DEPLOYMENT APPROVED' if all_pass else 'FAIL — DEPLOYMENT BLOCKED'}",
        f"Checks: {passed}/{total} passed",
        "",
        "## Checklist",
    ]

    for c in checks:
        icon = '[x]' if c['passed'] else '[ ]'
        lines.append(f"- {icon} {c['id']}: {c['description']}")
        if c['detail'] and not c['passed']:
            lines.append(f"  - {c['detail']}")

    lines.append("")

    if all_pass:
        lines.append("## Status: APPROVED FOR DEPLOYMENT")
    else:
        lines.append("## Status: BLOCKED")
        lines.append("Fix all failing checks before deploying.")

    lines.append("")

    with open(report_path, 'w') as f:
        f.write('\n'.join(lines))

    return report_path, all_pass


def main():
    parser = argparse.ArgumentParser(description='Agent 4: QA Verifier')
    parser.add_argument('--project-dir', default=None, help='Project root directory')
    args = parser.parse_args()

    project_dir = args.project_dir or os.path.dirname(os.path.dirname(__file__))
    public_dir = os.path.join(project_dir, 'public', 'data')
    validated_dir = os.path.join(project_dir, 'data', 'validated')
    qa_dir = os.path.join(project_dir, 'data', 'qa')

    print("Agent 4: Running QA Verification")
    print(f"  Public data: {public_dir}")
    print(f"  Validated data: {validated_dir}")
    print()

    checks = run_verification(public_dir, validated_dir, project_dir)
    report_path, all_pass = write_report(checks, qa_dir)

    print(f"\nReport: {report_path}")

    passed = sum(1 for c in checks if c['passed'])
    total = len(checks)

    if all_pass:
        print(f"\nAgent 4 Complete: ALL {total} CHECKS PASSED — DEPLOYMENT APPROVED")
    else:
        print(f"\nAgent 4 Complete: {passed}/{total} PASSED — DEPLOYMENT BLOCKED")
        sys.exit(1)


if __name__ == '__main__':
    main()
