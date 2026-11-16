#!/usr/bin/env python3
"""Run V59 cumulative static checks plus V60 source-research consistency checks.

Unlike the historical V59 runner, this writes only V60 report files and never
rewrites the V59 baseline reports.
"""
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
CHECKS = [
    ('v58_remaining_tracks', ['scripts/validate_remaining_tracks_session1_v58.py']),
    ('c_v57_track', ['scripts/validate_c_track_session1_v57.py']),
    ('learning_library', ['scripts/validate_learning_library.py']),
    ('session1_content_audit', ['scripts/audit_session1_learning_content.py']),
    ('non_python_revision', ['scripts/validate_session1_non_python_revision_v1.py']),
    ('go_v55_content_migration', ['scripts/validate_go_tutorial_interview_session1_v55.py']),
    ('go_reference_hash_consistency', ['scripts/validate_go_track_examples_v1.py']),
    ('go_typescript_source_mapping', ['scripts/validate_go_typescript_source_mappings_v1.py']),
    ('typescript_v56_track', ['scripts/validate_typescript_track_session1_v56.py']),
    ('sql_source_mapping', ['scripts/validate_sql_track_source_mapping_v1.py']),
    ('sql_authored_track', ['scripts/validate_sql_track_authored_v2.py']),
    ('csharp_track', ['scripts/validate_csharp_track_source_mapping_v1.py']),
    ('javascript_track', ['scripts/validate_javascript_track_source_mapping_v1.py']),
    ('java_track', ['scripts/validate_java_track_source_mapping_v1.py']),
    ('python_track', ['scripts/verify_python_learning_track_v1.py', '--verify']),
    ('platform_stabilization', ['scripts/validate_platform_stabilization.py']),
    ('study_plan', ['scripts/validate_study_plan.py']),
    ('recommendations', ['scripts/validate_recommendations.py']),
    ('project_workspace', ['scripts/validate_project_workspace.py']),
    ('interview_journal', ['scripts/validate_interview_journal.py']),
    ('interview_readiness', ['scripts/validate_interview_readiness.py']),
    ('code_playground', ['scripts/validate_code_playground.py']),
    ('dsa_platform', ['scripts/validate_dsa_platform.py']),
    ('dsa_code_judge', ['scripts/validate_dsa_code_judge.py']),
    ('dsa_practice_feedback', ['scripts/validate_dsa_practice_feedback.py']),
    ('runner_infrastructure', ['scripts/validate_runner_infrastructure.py']),
    ('dsa_implementation_coverage', ['scripts/validate_dsa_implementation_coverage.py']),
    ('dsa_judge_candidate_coverage', ['scripts/validate_dsa_judge_candidate_coverage.py']),
    ('dsa_judge_migration', ['scripts/validate_dsa_judge_migration.py']),
    ('dsa_content_quality', ['scripts/audit_dsa_content_quality.py']),
    ('v59_topic_source_mapping', ['scripts/validate_remaining_source_sections_session1_v59.py']),
    ('v47_migration_static_sql', ['scripts/validate_v47_migration_session1_v59.py']),
    ('v60_source_research', ['scripts/validate_v60_source_research_updates.py']),
]

results = []
for name, command in CHECKS:
    start = time.time()
    try:
        proc = subprocess.run([sys.executable, *command], cwd=ROOT, text=True,
                              capture_output=True, timeout=240)
        status = 'PASS' if proc.returncode == 0 else 'FAIL'
        result = {
            'name': name, 'command': command, 'status': status,
            'exitCode': proc.returncode, 'durationSeconds': round(time.time()-start, 2),
            'stdout': proc.stdout, 'stderr': proc.stderr,
        }
    except subprocess.TimeoutExpired as exc:
        result = {
            'name': name, 'command': command, 'status': 'TIMEOUT',
            'exitCode': None, 'durationSeconds': round(time.time()-start, 2),
            'stdout': exc.stdout or '', 'stderr': exc.stderr or '',
        }
    results.append(result)
    print(f'{name}: {result["status"]} ({result["durationSeconds"]}s)')

passed = sum(x['status'] == 'PASS' for x in results)
failed = sum(x['status'] == 'FAIL' for x in results)
timed_out = sum(x['status'] == 'TIMEOUT' for x in results)
report = {
    'schemaVersion': 1,
    'baseline': 'V59',
    'increment': 'V60: canonical Rust stable Book deep-link repair and C++ edition-status clarification',
    'scope': '33 cumulative static/local checks; no MySQL/Flyway execution, trusted runner, independent human review, or live deployment validation',
    'checks': results,
    'passed': passed,
    'failed': failed,
    'timedOut': timed_out,
}
(ROOT / 'docs/V60_STATIC_REGRESSION_RESULTS.json').write_text(
    json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
with (ROOT / 'docs/V60_STATIC_REGRESSION_RESULTS.md').open('w', encoding='utf-8') as stream:
    stream.write('# V60 Static Regression Results\n\n')
    stream.write('Baseline: V59. Increment: canonical Rust stable Book deep-link repair and C++ edition-status clarification.\n\n')
    stream.write(f'**Result: {passed}/{len(CHECKS)} passed; {failed} failed; {timed_out} timed out.**\n\n')
    stream.write('| Check | Result | Duration |\n|---|---:|---:|\n')
    for item in results:
        stream.write(f'| {item["name"]} | {item["status"]} | {item["durationSeconds"]}s |\n')
    stream.write('\nThe suite includes the 32 retained V59 regression checks plus the V60 metadata consistency validator. Separate in-session runs also returned 144/144 DSA implementation local passes; C++/Kotlin/PHP/Ruby 12/12 syntax checks; and Swift 12/12 parse checks. Dart and Rust toolchains were unavailable, so those checks were NOT RUN; C#/.NET and MySQL SQL runtime checks were also NOT RUN because the required SDK/server were unavailable. These local-only results are not counted in this 33-check suite and are not trusted-runner evidence. The suite does not certify source accuracy, normative-edition alignment, independent editorial approval, trusted-runner code execution, MySQL/Flyway behavior, live runner isolation/security, backend integration or frontend browser/accessibility release readiness.\n')

print(f'V60 cumulative static regression: {passed}/{len(CHECKS)} checks passed; {failed} failed; {timed_out} timed out')
if failed or timed_out:
    sys.exit(1)
