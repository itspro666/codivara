#!/usr/bin/env python3
"""Run V57 regression suite plus V58 seven-track authoring and local syntax checks."""
from pathlib import Path
import subprocess,json,sys,time
ROOT=Path(__file__).resolve().parents[1]
checks=[
('v58_remaining_tracks',['scripts/validate_remaining_tracks_session1_v58.py']),
('c_v57_track',['scripts/validate_c_track_session1_v57.py']),
('learning_library',['scripts/validate_learning_library.py']),
('session1_content_audit',['scripts/audit_session1_learning_content.py']),
('non_python_revision',['scripts/validate_session1_non_python_revision_v1.py']),
('go_v55_content_migration',['scripts/validate_go_tutorial_interview_session1_v55.py']),
('go_reference_hash_consistency',['scripts/validate_go_track_examples_v1.py']),
('go_typescript_source_mapping',['scripts/validate_go_typescript_source_mappings_v1.py']),
('typescript_v56_track',['scripts/validate_typescript_track_session1_v56.py']),
('sql_source_mapping',['scripts/validate_sql_track_source_mapping_v1.py']),
('sql_authored_track',['scripts/validate_sql_track_authored_v2.py']),
('csharp_track',['scripts/validate_csharp_track_source_mapping_v1.py']),
('javascript_track',['scripts/validate_javascript_track_source_mapping_v1.py']),
('java_track',['scripts/validate_java_track_source_mapping_v1.py']),
('python_track',['scripts/verify_python_learning_track_v1.py','--verify']),
('platform_stabilization',['scripts/validate_platform_stabilization.py']),
('study_plan',['scripts/validate_study_plan.py']),
('recommendations',['scripts/validate_recommendations.py']),
('project_workspace',['scripts/validate_project_workspace.py']),
('interview_journal',['scripts/validate_interview_journal.py']),
('interview_readiness',['scripts/validate_interview_readiness.py']),
('code_playground',['scripts/validate_code_playground.py']),
('dsa_platform',['scripts/validate_dsa_platform.py']),
('dsa_code_judge',['scripts/validate_dsa_code_judge.py']),
('dsa_practice_feedback',['scripts/validate_dsa_practice_feedback.py']),
('runner_infrastructure',['scripts/validate_runner_infrastructure.py']),
('dsa_implementation_coverage',['scripts/validate_dsa_implementation_coverage.py']),
('dsa_judge_candidate_coverage',['scripts/validate_dsa_judge_candidate_coverage.py']),
('dsa_judge_migration',['scripts/validate_dsa_judge_migration.py']),
('dsa_content_quality',['scripts/audit_dsa_content_quality.py']),
]
results=[]
for name,cmd in checks:
 start=time.time()
 try:
  p=subprocess.run([sys.executable,*cmd],cwd=ROOT,text=True,capture_output=True,timeout=180)
  status='PASS' if p.returncode==0 else 'FAIL'
  results.append({'name':name,'command':cmd,'status':status,'exitCode':p.returncode,'durationSeconds':round(time.time()-start,2),'stdout':p.stdout,'stderr':p.stderr})
 except subprocess.TimeoutExpired as e:
  results.append({'name':name,'command':cmd,'status':'TIMEOUT','exitCode':None,'durationSeconds':round(time.time()-start,2),'stdout':e.stdout or '', 'stderr':e.stderr or ''})
 print(f'{name}: {results[-1]["status"]} ({results[-1]["durationSeconds"]}s)')
report={'schemaVersion':1,'baseline':'V57','increment':'V58: seven remaining language-track drafts, V46 UPDATE-only migration, inventory/validator refresh and local syntax smoke checks','scope':'Static/source validators and syntax-only local checks; no MySQL/Flyway execution, trusted runner, independent review, or live deployment validation','checks':results,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'timedOut':sum(x['status']=='TIMEOUT' for x in results)}
(ROOT/'docs/V58_STATIC_REGRESSION_RESULTS.json').write_text(json.dumps(report,indent=2)+'\n')
with (ROOT/'docs/V58_STATIC_REGRESSION_RESULTS.md').open('w',encoding='utf-8') as f:
 f.write('# V58 Static Regression Results\n\nBaseline: V57. Increment: C++, Dart, Kotlin, PHP, Ruby, Rust and Swift draft authoring; V46 migration; inventory refresh.\n\n')
 f.write(f"**Result: {report['passed']}/{len(checks)} passed; {report['failed']} failed; {report['timedOut']} timed out.**\n\n")
 f.write('| Check | Result | Duration |\n|---|---:|---:|\n')
 for x in results: f.write(f"| {x['name']} | {x['status']} | {x['durationSeconds']}s |\n")
 f.write('\nThe language smoke check covers starter snippets only: C++/Kotlin/PHP/Ruby syntax checks and Swift parsing ran locally; Dart and Rust toolchains were unavailable. These checks do not establish full topic correctness or runtime behavior. No MySQL/Flyway, trusted-runner, independent editorial, live browser, backend integration or production security tests were performed.\n')
if report['failed'] or report['timedOut']:
 print('V58 regression suite has failures/timeouts; inspect docs/V58_STATIC_REGRESSION_RESULTS.json'); sys.exit(1)
