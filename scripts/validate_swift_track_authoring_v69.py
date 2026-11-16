#!/usr/bin/env python3
"""Validate and locally compile/run Codivara Swift V69 content specimens."""
from __future__ import annotations
from pathlib import Path
import hashlib, json, re, statistics, subprocess, tempfile, time

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content/library/swift'
DOCS = ROOT / 'docs'
KINDS = ('reference', 'tutorial', 'interview')

def run(cmd, cwd=None, timeout=180):
    started = time.monotonic()
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return {
        'command': cmd, 'return_code': p.returncode,
        'stdout': p.stdout.strip(), 'stderr': p.stderr.strip(),
        'duration_seconds': round(time.monotonic()-started, 3)
    }

compiler = run(['swiftc', '--version'])
assert compiler['return_code'] == 0, compiler
swift_version = compiler['stdout'].splitlines()[0]
# Explicitly require the actual toolchain observed during this work.
assert 'Swift version 6.2.1' in swift_version, swift_version
swiftpm = run(['swift', 'package', '--version'])
assert swiftpm['return_code'] == 0, swiftpm

folders = sorted(p for p in LIB.iterdir() if p.is_dir())
assert len(folders) == 12, len(folders)
records, smoke, unique = [], [], {}
for folder in folders:
    for kind in KINDS:
        path = folder / f'{kind}.md'
        assert path.is_file(), path
        text = path.read_text(encoding='utf-8')
        words = re.findall(r"\b[\w'-]+\b", text)
        assert len(words) >= 450, (path, len(words))
        assert text.count('```') % 2 == 0, path
        assert 'Status: DRAFT' in text and 'Publication: NOT_PUBLISHED' in text, path
        assert 'PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW' in text, path
        assert '## Topic-specific official source locations (review pending)' in text, path
        assert len(re.findall(r'^- \[.+\]\(https://', text, re.M)) >= 2, path
        records.append({
            'path': str(path.relative_to(ROOT)), 'word_count': len(words),
            'code_blocks': len(re.findall(r'```[^\n]*\n.*?\n```', text, re.S)),
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()
        })
    reference = (folder / 'reference.md').read_text(encoding='utf-8')
    blocks = re.findall(r'```swift\n(.*?)\n```', reference, re.S)
    assert blocks, folder
    specimen = blocks[0].strip()
    digest = hashlib.sha256(specimen.encode('utf-8')).hexdigest()
    assert digest not in unique, (unique.get(digest), folder.name)
    unique[digest] = folder.name
    with tempfile.TemporaryDirectory(prefix='codivara-swift-v69-') as td:
        source = Path(td) / 'main.swift'
        executable = Path(td) / 'specimen'
        source.write_text(specimen + '\n', encoding='utf-8')
        command = ['swiftc', '-swift-version', '6']
        if '@main' in specimen:
            command += ['-parse-as-library']
        command += [str(source), '-o', str(executable)]
        compiled = run(command, timeout=180)
        assert compiled['return_code'] == 0, (folder.name, compiled)
        executed = run([str(executable)], timeout=30)
        assert executed['return_code'] == 0, (folder.name, executed)
        assert executed['stdout'], (folder.name, 'empty output')
        smoke.append({
            'topic': folder.name, 'source_sha256': digest,
            'compile': 'PASS', 'run': 'PASS',
            'compile_command': command, 'stdout': executed['stdout'],
            'compile_stderr': compiled['stderr'], 'run_stderr': executed['stderr']
        })

# Independent SwiftPM integration smoke test: a clean no-dependency package.
package_result = None
with tempfile.TemporaryDirectory(prefix='codivara-swiftpm-v69-') as td:
    pkg = Path(td) / 'CodivaraSwiftV69Smoke'
    pkg.mkdir()
    (pkg / 'Package.swift').write_text('''// swift-tools-version: 6.0
import PackageDescription
let package = Package(
    name: "CodivaraSwiftV69Smoke",
    products: [.library(name: "CodivaraSwiftV69Smoke", targets: ["CodivaraSwiftV69Smoke"])],
    targets: [
        .target(name: "CodivaraSwiftV69Smoke"),
        .testTarget(name: "CodivaraSwiftV69SmokeTests", dependencies: ["CodivaraSwiftV69Smoke"])
    ]
)
''', encoding='utf-8')
    src = pkg / 'Sources/CodivaraSwiftV69Smoke'
    tests = pkg / 'Tests/CodivaraSwiftV69SmokeTests'
    src.mkdir(parents=True); tests.mkdir(parents=True)
    (src / 'Greeting.swift').write_text('public func greeting(_ name: String) -> String { "Hello, \\(name)" }\n', encoding='utf-8')
    (tests / 'GreetingTests.swift').write_text('''import Testing
@testable import CodivaraSwiftV69Smoke
@Test func greetingUsesSuppliedName() {
    #expect(greeting("Codivara") == "Hello, Codivara")
}
''', encoding='utf-8')
    package_result = run(['swift', 'test'], cwd=pkg, timeout=300)
    assert package_result['return_code'] == 0, package_result
    assert re.search(r'✔ Test run with 1 test in \d+ suites passed', package_result['stdout']), package_result

counts = [x['word_count'] for x in records]
report = {
    'validator': 'Codivara Swift Track Authoring V69', 'result': 'PASS',
    'compiler': swift_version, 'swift_package_manager': swiftpm['stdout'],
    'host_target': 'x86_64-unknown-linux-gnu', 'language_mode': 'Swift 6',
    'topics': len(folders), 'records': len(records), 'total_words': sum(counts),
    'minimum_words_per_record': min(counts), 'median_words_per_record': statistics.median(counts),
    'unique_reference_specimens': len(unique), 'duplicate_reference_specimens': 0,
    'reference_compile_passed': sum(x['compile']=='PASS' for x in smoke),
    'reference_runtime_passed': sum(x['run']=='PASS' for x in smoke),
    'reference_smoke_tests': smoke, 'swiftpm_clean_package_test': package_result,
    'record_inventory': records,
    'limitations': [
        'Local compiler and SwiftPM checks only; not a trusted isolated runner.',
        'Host is x86_64-unknown-linux-gnu. Apple SDKs, Xcode, iOS, macOS, watchOS and tvOS targets were not tested.',
        'No external packages or network dependency resolution were included in the SwiftPM smoke package.',
        'Concurrency validation is a deterministic actor reservation example, not a stress proof or exhaustive scheduler test.',
        'Exact claim-to-source verification, canonical rendered DocC review, version/platform review, licensing and independent editorial approval remain pending.',
        'Static and local toolchain passes do not authorize publication; all records remain DRAFT and NOT_PUBLISHED.'
    ]
}
out = DOCS / 'SWIFT_TRACK_VALIDATION_V69.json'
out.write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps({k:report[k] for k in ('result','compiler','swift_package_manager','host_target','topics','records','total_words','minimum_words_per_record','median_words_per_record','unique_reference_specimens','reference_compile_passed','reference_runtime_passed')}, indent=2))
print('SwiftPM test:', package_result['stdout'].splitlines()[-5:])
