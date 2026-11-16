#!/usr/bin/env python3
"""Compile and run the 12 Java 21 reference examples locally, never trusted runner."""
from __future__ import annotations
import hashlib,json,re,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/java'
OUT=ROOT/'content/java-track-execution-evidence-v1.json'
SLUGS=sorted(p.name for p in LIB.iterdir() if p.is_dir())
MAIN_CLASSES={
 'classes-objects-constructors-and-records':'RecordInvariantDemo',
 'concurrency-threads-and-virtual-threads':'VirtualThreadDemo',
 'control-flow-arrays-and-strings':'ArraysAndStrings',
 'exceptions-packages-and-access-control':'ExceptionBoundary',
 'garbage-collection-and-performance-tuning':'HeapSnapshot',
 'generics-and-collections-framework':'CollectionsDemo',
 'inheritance-interfaces-and-polymorphism':'DispatchDemo',
 'jdk-source-files-and-program-execution':'HelloCodivara',
 'jvm-class-loading-and-memory-areas':'ClassIdentityDemo',
 'lambdas-functional-interfaces-and-stream-api':'StreamPipelineDemo',
 'primitive-types-references-and-operators':'ValueSemantics',
 'reflection-annotations-modules-and-i-o':'ReflectionDemo',
}

def main():
    javac=subprocess.run(['javac','-version'],capture_output=True,text=True,timeout=10)
    java=subprocess.run(['java','-version'],capture_output=True,text=True,timeout=10)
    toolchain=(javac.stderr or javac.stdout).strip().splitlines()[0]
    runtime=(java.stderr or java.stdout).strip().splitlines()[0]
    if javac.returncode or java.returncode or '21.' not in toolchain or '21.' not in runtime:
        raise SystemExit(f'Java 21 required; found {toolchain} / {runtime}')
    results={}
    for slug in SLUGS:
        text=(LIB/slug/'reference.md').read_text(encoding='utf-8')
        match=re.search(r'```java\n(.*?)\n```',text,re.S)
        if not match: raise SystemExit(f'no Java sample for {slug}')
        source=match.group(1)
        digest=hashlib.sha256(source.encode()).hexdigest()
        # Every example is a self-contained default-package lab; run from an isolated temp dir.
        main_class=MAIN_CLASSES.get(slug)
        if not main_class or not re.search(rf'\bclass\s+{re.escape(main_class)}\b[\s\S]*?public\s+static\s+void\s+main\s*\(',source):
            raise SystemExit(f'main class contract missing for {slug}')
        with tempfile.TemporaryDirectory(prefix='codivara-java21-') as td:
            root=Path(td); src=root/'Main.java'; out=root/'out'; out.mkdir()
            src.write_text(source+'\n',encoding='utf-8')
            comp=subprocess.run(['javac','--release','21','-encoding','UTF-8','-d',str(out),str(src)],capture_output=True,text=True,timeout=15)
            if comp.returncode:
                raise SystemExit(f'COMPILE FAIL {slug}:\n{comp.stdout}\n{comp.stderr}')
            run=subprocess.run(['java','-cp',str(out),main_class],capture_output=True,text=True,timeout=15)
            if run.returncode:
                raise SystemExit(f'RUN FAIL {slug}:\n{run.stdout}\n{run.stderr}')
            result={'sha256':digest,'mainClass':main_class,'compileExitCode':comp.returncode,'exitCode':run.returncode,
                    'stdout':run.stdout,'stderr':run.stderr,'executionStatus':'PASSED_LOCAL_JDK_21_ONLY',
                    'evidenceOrigin':'LOCAL_SUBPROCESS_NOT_TRUSTED_RUNNER'}
            results[slug]=result
            print(f'PASS java/{slug} — {main_class}')
    evidence={'revision':'java-track-execution-evidence-v1','language':'Java','sourceEdition':'Java SE 21',
              'toolchain':toolchain,'runtime':runtime,'platform':'local subprocess sandbox temporary directory',
              'status':'LOCAL_EXECUTION_EVIDENCE_ONLY','passedLocalExamples':len(results),'totalExamples':len(results),
              'trustedRunnerExecution':'PENDING_FOR_ALL_CODE_BEARING_RECORDS','publicationEligible':False,
              'independentEditorialReview':'PENDING','mysqlFlywayExecution':'NOT_PERFORMED','results':results}
    OUT.write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8')
    print(f'PASS Java local execution: {len(results)}/{len(results)} examples on {toolchain}; NOT trusted-runner evidence')

if __name__=='__main__': main()
