#!/usr/bin/env python3
"""Run the cumulative V58 regression set plus V59 source-mapping/migration checks."""
from pathlib import Path
import subprocess, json, sys, time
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
('v59_topic_source_mapping',['scripts/validate_remaining_source_sections_session1_v59.py']),
('v47_migration_static_sql',['scripts/validate_v47_migration_session1_v59.py']),
]
results=[]
for name,cmd in checks:
 start=time.time()
 try:
  p=subprocess.run([sys.executable,*cmd],cwd=ROOT,text=True,capture_output=True,timeout=180)
  status='PASS' if p.returncode==0 else 'FAIL'
  result={'name':name,'command':cmd,'status':status,'exitCode':p.returncode,'durationSeconds':round(time.time()-start,2),'stdout':p.stdout,'stderr':p.stderr}
 except subprocess.TimeoutExpired as e:
  result={'name':name,'command':cmd,'status':'TIMEOUT','exitCode':None,'durationSeconds':round(time.time()-start,2),'stdout':e.stdout or '', 'stderr':e.stderr or ''}
 results.append(result)
 print(f'{name}: {result["status"]} ({result["durationSeconds"]}s)')
report={'schemaVersion':1,'baseline':'V58','increment':'V59: topic-specific source mappings for remaining 84 topics and UPDATE-only V47 provenance migration','scope':'Static/source validators and regression checks; no MySQL/Flyway execution, trusted runner, independent human review, or live deployment validation','checks':results,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'timedOut':sum(x['status']=='TIMEOUT' for x in results)}
(ROOT/'docs/V59_STATIC_REGRESSION_RESULTS.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
with (ROOT/'docs/V59_STATIC_REGRESSION_RESULTS.md').open('w',encoding='utf-8') as f:
 f.write('# V59 Static Regression Results\n\nBaseline: V58. Increment: 84 topic-level source mappings, provenance-aware V47 migration and inventory/validator update.\n\n')
 f.write(f"**Result: {report['passed']}/{len(checks)} passed; {report['failed']} failed; {report['timedOut']} timed out.**\n\n")
 f.write('| Check | Result | Duration |\n|---|---:|---:|\n')
 for x in results: f.write(f"| {x['name']} | {x['status']} | {x['durationSeconds']}s |\n")
 f.write('\nThe tests are static validators and local regression checks. They do not certify source accuracy, normative-edition alignment, independent editorial approval, trusted-runner code execution, MySQL/Flyway behavior, live runner isolation/security, backend integration or frontend browser/accessibility release readiness.\n')
if report['failed'] or report['timedOut']:
 print('V59 static regression has failures/timeouts; inspect docs/V59_STATIC_REGRESSION_RESULTS.json')
 sys.exit(1)
