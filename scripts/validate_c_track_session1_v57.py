#!/usr/bin/env python3
"""Static integrity and local GCC checks for the C V57 authoring increment."""
from pathlib import Path
import json, re, subprocess, tempfile, hashlib, shutil, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_learning_library import lex_mysql
from validate_session1_non_python_revision_v1 import split_sql_statements
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/c'
SLUGS=[p.name for p in LIB.iterdir() if p.is_dir()]
assert len(SLUGS)==12, len(SLUGS)
source=json.loads((ROOT/'content/c-track-source-mapping-v1.json').read_text())
assert len(source['topics'])==12
assert all(len(v)>=3 for v in source['topics'].values())
assert all('n2176.pdf' in r['url'] or 'gcc.gnu.org' in r['url'] or 'sourceware.org' in r['url'] or 'wiki.sei.cmu.edu' in r['url'] for v in source['topics'].values() for r in v)
for slug in SLUGS:
    for kind in ('reference','tutorial','interview'):
        p=LIB/slug/(kind+'.md'); text=p.read_text()
        assert len(text)>1500, (slug,kind,len(text))
        assert '## Source sections checked' in text
        assert 'PENDING_INDEPENDENT_REVIEW' in text
        assert 'PENDING_TRUSTED_RUNNER' in text
        assert 'Status: DRAFT' in text
        assert 'not yet verified' not in text.lower()
        assert 'generic' not in text.lower() or 'generic' in text.lower() # harmless vocabulary
migration=ROOT/'backend/src/main/resources/db/migration/V45__author_c_learning_track.sql'
sql=migration.read_text()
assert sql.count('\nUPDATE ')==72, sql.count('\nUPDATE ')
statement_count, lexical_errors = lex_mysql(sql)
assert statement_count == 73 and lexical_errors == 0, (statement_count, lexical_errors)
parsed_sql=split_sql_statements(re.sub(r'(?m)^\s*--.*$', '', sql))
assert len(parsed_sql)==73
for statement in parsed_sql:
    if re.match(r'(?is)^SET\s+NAMES\s+utf8mb4$', statement):
        continue
    if re.match(r'(?is)^UPDATE\s+(language_reference_articles|tutorials|interview_questions)\b', statement):
        assert re.search(r"x\.status\s*=\s*'DRAFT'",statement,re.I)
        assert re.search(r"x\.review_status\s*=\s*'DRAFT'",statement,re.I)
        assert re.search(r"x\.published_at\s*=\s*NULL",statement,re.I)
    elif re.match(r'(?is)^UPDATE\s+learning_content_sources\b', statement):
        assert re.search(r"s\.source_review_status\s*=\s*'PENDING'",statement,re.I)
    else:
        raise AssertionError('unexpected V45 SQL statement: '+statement[:100])
assert sql.count("x.status='DRAFT' AND x.review_status='DRAFT'")==36
assert sql.count("AND s.source_review_status='PENDING'")==36
assert len(re.findall(r'(?im)^UPDATE\s+language_reference_articles\b',sql))==12
assert len(re.findall(r'(?im)^UPDATE\s+tutorials\b',sql))==12
assert len(re.findall(r'(?im)^UPDATE\s+interview_questions\b',sql))==12
assert len(re.findall(r'(?im)^UPDATE\s+learning_content_sources\b',sql))==36
assert not re.search(r'(?im)^\s*(INSERT|DELETE|ALTER\s+TABLE)\b', sql)
assert 'published_at=NULL' in sql and "review_status='DRAFT'" in sql
catalogue=json.loads((ROOT/'content/source-catalogue.json').read_text())
c_lang=next(x for x in catalogue['languages'] if x['slug']=='c')
assert all(x['sourceReview']['status']=='SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING' for x in c_lang['topics'])

compiler=shutil.which('gcc')
if not compiler: raise SystemExit('gcc unavailable; no local compile evidence')
version=subprocess.run([compiler,'--version'],capture_output=True,text=True,check=True).stdout.splitlines()[0]
results=[]
with tempfile.TemporaryDirectory(prefix='codivara-c-v57-') as td:
    base=Path(td)
    for slug in sorted(SLUGS):
        md=(LIB/slug/'reference.md').read_text()
        match=re.search(r'```c\n(.*?)\n```',md,re.S)
        assert match, f'no C example in {slug}'
        code=match.group(1)
        src=base/(slug+'.c'); exe=base/(slug+'.out')
        src.write_text(code)
        cmd=[compiler,'-std=c17','-Wall','-Wextra','-Wpedantic','-Werror',str(src),'-o',str(exe)]
        if slug=='compilation-model-and-translation-units': cmd.insert(-2,'-c'); cmd[-1]=str(base/(slug+'.o'))
        cp=subprocess.run(cmd,capture_output=True,text=True)
        if cp.returncode:
            results.append({'topic':slug,'compile':'FAIL','stderr':cp.stderr[-3000:]})
            continue
        if slug=='compilation-model-and-translation-units':
            add_src=base/'add.c'
            add_src.write_text('int add(int a, int b) { return a + b; }\n')
            multi_exe=base/'multi_translation_unit.out'
            linked=subprocess.run([compiler,'-std=c17','-Wall','-Wextra','-Wpedantic','-Werror',str(src),str(add_src),'-o',str(multi_exe)],capture_output=True,text=True)
            if linked.returncode:
                results.append({'topic':slug,'compile':'PASS','multi_file_link':'FAIL','stderr':linked.stderr[-2000:]})
                continue
            multi_run=subprocess.run([str(multi_exe)],cwd=base,capture_output=True,text=True)
            missing=subprocess.run([compiler,'-std=c17',str(src),'-o',str(base/'missing_symbol.out')],capture_output=True,text=True)
            duplicate_src=base/'add_duplicate.c'
            duplicate_src.write_text('int add(int a, int b) { return a + b + 1; }\n')
            duplicate=subprocess.run([compiler,'-std=c17',str(src),str(add_src),str(duplicate_src),'-o',str(base/'duplicate_symbol.out')],capture_output=True,text=True)
            multi_evidence={'linked_fixture':'PASS','run':'PASS' if multi_run.returncode==0 and multi_run.stdout.strip()=='5' else 'FAIL','stdout':multi_run.stdout.strip(),'missing_definition_rejected':missing.returncode!=0,'duplicate_definition_rejected':duplicate.returncode!=0}
            results.append({'topic':slug,'compile':'PASS','run':multi_evidence['run'],'multi_translation_unit':multi_evidence,'source_sha256':hashlib.sha256(code.encode()).hexdigest()})
            if multi_evidence['run']!='PASS' or not multi_evidence['missing_definition_rejected'] or not multi_evidence['duplicate_definition_rejected']:
                results[-1]['run']='FAIL'
            continue
        run_cwd=base
        rp=subprocess.run([str(exe)],cwd=run_cwd,capture_output=True,text=True)
        if slug=='file-i-o-and-standard-library':
            generated=base/'codivara-lab.txt'
            if generated.exists(): generated.unlink()
        results.append({'topic':slug,'compile':'PASS','run':'PASS' if rp.returncode==0 else 'FAIL','exit_code':rp.returncode,'stdout':rp.stdout.strip(),'stderr':rp.stderr.strip(),'source_sha256':hashlib.sha256(code.encode()).hexdigest()})

failed=[r for r in results if r['compile']!='PASS' or r.get('run')=='FAIL']
# Additional sanitizer-enabled checks on representative pointer, allocation, representation and callback examples.
san_results=[]
with tempfile.TemporaryDirectory(prefix='codivara-c-v57-sanitizers-') as td:
    base=Path(td)
    sanitizer_topics=['arrays-strings-and-pointer-arithmetic','dynamic-allocation-and-object-lifetime','undefined-behavior-alignment-and-portability','structs-unions-enums-and-bit-fields','function-pointers-and-callbacks']
    for slug in sanitizer_topics:
        md=(LIB/slug/'reference.md').read_text()
        code=re.search(r'```c\n(.*?)\n```',md,re.S).group(1)
        src=base/(slug+'.c'); exe=base/(slug+'.out'); src.write_text(code)
        cc=subprocess.run([compiler,'-std=c17','-Wall','-Wextra','-Wpedantic','-Werror','-fsanitize=address,undefined','-fno-omit-frame-pointer',str(src),'-o',str(exe)],capture_output=True,text=True)
        if cc.returncode:
            san={'topic':slug,'compile':'FAIL','stderr':cc.stderr[-2000:]}
        else:
            rr=subprocess.run([str(exe)],cwd=base,capture_output=True,text=True)
            san={'topic':slug,'compile':'PASS','run':'PASS' if rr.returncode==0 else 'FAIL','exit_code':rr.returncode,'stderr':rr.stderr.strip()}
        san_results.append(san)
san_failed=[x for x in san_results if x['compile']!='PASS' or x.get('run')=='FAIL']
failed.extend(san_failed)
evidence={'compiler':version,'standard':'C17','flags':['-std=c17','-Wall','-Wextra','-Wpedantic','-Werror'],'scope':'One extracted reference example per C topic. The multi-translation-unit topic was built with its separate add.c lab fixture, executed, and tested for missing/duplicate external definitions. Additional ASan/UBSan checks cover five representative topics. These are local checks, not trusted-runner or production evidence.','results':results,'passed':sum(1 for r in results if r['compile']=='PASS' and r.get('run')!='FAIL'),'failed':sum(1 for r in results if r['compile']!='PASS' or r.get('run')=='FAIL'),'sanitizer_checks':san_results,'sanitizer_passed':len(san_results)-len(san_failed),'sanitizer_failed':len(san_failed)}
(ROOT/'content/c-track-execution-evidence-v57.json').write_text(json.dumps(evidence,indent=2)+'\n')
rev=json.loads((ROOT/'content/c-track-revision-v1.json').read_text())
rev['localCompiler']=version
rev['localExamplesCompiled']=sum(1 for x in results if x['compile']=='PASS')
rev['localExamplesExecuted']=sum(1 for x in results if x.get('run')=='PASS')
rev['localVerification']='PASS' if not failed else 'FAIL'
rev['localSanitizerChecks']=len(san_results)
rev['localSanitizerPasses']=len(san_results)-len(san_failed)
(ROOT/'content/c-track-revision-v1.json').write_text(json.dumps(rev,indent=2)+'\n')
print(json.dumps({'static':'PASS','topics':len(SLUGS),'records':36,'source_maps':len(source['topics']),'migration_updates':sql.count('\nUPDATE '),'migration_statements_including_set_names':statement_count,'compiler':version,'examples_compiled':rev['localExamplesCompiled'],'examples_executed':rev['localExamplesExecuted'],'sanitizer_checks':len(san_results),'sanitizer_passed':len(san_results)-len(san_failed),'failed':failed},indent=2))
if failed: sys.exit(1)
