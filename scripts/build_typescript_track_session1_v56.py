#!/usr/bin/env python3
"""Author all TypeScript topic drafts and guarded UPDATE-only V44 migration."""
from pathlib import Path
import json, hashlib
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/typescript'
DATE='2026-11-15'
TS='TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification'
TOPICS={
'everyday-types-and-type-inference':('Everyday types and type inference',
'Annotate public boundaries where intent is not obvious; otherwise let the compiler infer local values. TypeScript types are erased and do not change JavaScript runtime values. `unknown` is the safe top type for untrusted values; unlike `any`, it requires narrowing before use.',
"const label = 'Codivara';\nlet count = 3;\nconst maybe: unknown = JSON.parse('{\"active\":true}');\nif (typeof maybe === 'object' && maybe !== null && 'active' in maybe && typeof maybe.active === 'boolean') {\n  console.log(label, count + 1, maybe.active);\n}\n// @ts-expect-error: a string is not assignable to number\ncount = 'four';",
'Inference derives `label` as the literal string type, `count` as number, and `maybe` as unknown. The property access is safe only after object, null, property-existence and boolean checks. `@ts-expect-error` makes the intentional compile-time failure part of the example.',
'Inference can widen mutable values; JSON.parse returns any in the standard library declaration, so assigning its result to unknown immediately restores a safe boundary. A type annotation cannot validate network data. Compiler flags such as strictNullChecks affect diagnostics and must be pinned.',
'Create typed boundaries for a function accepting a numeric quantity. Compare inferred and explicit annotations, then parse malformed JSON and show why a static type alone is insufficient.',
'What does TypeScript infer, and why should untrusted input be treated as unknown?',
'The compiler infers types from initializers and usage; explicit annotations are useful at stable API boundaries. `unknown` accepts arbitrary values but blocks unsafe operations until code narrows it. Types are erased, so runtime input still needs validation.',
'Inference reduces annotation noise but is affected by widening, contextual typing and compiler options. `any` opts out of checking and can spread unsafety; `unknown` forces the program to establish facts. A type assertion changes the compiler view only and performs no runtime check.',
['When does a const variable receive a literal type?','How does unknown differ from any?','What does strictNullChecks change?','Why is a type assertion not validation?']),
'functions-object-types-and-arrays':('Functions, object types and arrays',
'Function types describe parameter and return contracts; optional and default parameters affect call shape, while rest parameters collect variable-length inputs. Object types are structural. Readonly properties and readonly arrays restrict writes through a particular reference but do not freeze runtime objects.',
"type User = { id: string; displayName: string; tags?: readonly string[] };\ntype Formatter = (user: User, prefix?: string) => string;\nconst formatUser: Formatter = (user, prefix = 'user') => `${prefix}:${user.id}:${user.displayName}`;\nconst tags: readonly string[] = ['typescript', 'api'];\nconst user: User = { id: 'u-7', displayName: 'Ari', tags };\nconsole.log(formatUser(user));\n// @ts-expect-error readonly array cannot be mutated through this reference\ntags.push('unsafe');",
'The alias gives a reusable object contract; the optional property may be absent, and the callback type makes the return type explicit. The default parameter supplies a value when the argument is omitted or undefined. Readonly prevents this reference from calling mutating array methods at compile time.',
'Optional is not the same as nullable. Readonly is shallow and compile-time only. JavaScript callers can violate declarations, and array/object aliasing means another mutable reference may still change the same runtime object.',
'Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.',
'How do TypeScript function and object types model API contracts, and what does readonly guarantee?',
'Function types constrain accepted arguments and returned values; object types are structurally checked. `readonly` prevents writes through that typed reference during compilation, but it neither deep-freezes nor validates the runtime object.',
'Optional properties model possible absence, while union with null models an explicit null value. Function parameter variance and contextual typing affect assignability. Readonly is a static access restriction; use runtime copying/freezing when runtime immutability is required.',
['What is the difference between `name?: string` and `name: string | undefined`?','Does readonly freeze an object?','How are rest parameters typed?','Why can aliasing defeat assumptions about readonly?']),
'unions-intersections-and-narrowing':('Unions, intersections and narrowing',
'Union types express alternatives; code must narrow before using members that are not common to every alternative. Discriminated unions use a shared literal property to make control flow exhaustive. Intersections combine requirements, but conflicting property types can produce unusable types.',
"type Result<T> = { kind: 'ok'; value: T } | { kind: 'error'; message: string };\nfunction unwrap<T>(result: Result<T>): T {\n  switch (result.kind) {\n    case 'ok': return result.value;\n    case 'error': throw new Error(result.message);\n    default: { const exhaustive: never = result; return exhaustive; }\n  }\n}\nconsole.log(unwrap({ kind: 'ok', value: 42 }));",
'The literal `kind` discriminant narrows the union in each switch branch. If a new variant is added and not handled, assignment to never fails compilation, providing an exhaustiveness check.',
'Narrowing is control-flow-sensitive and can be invalidated by mutation or aliasing in complex code. `in` checks property presence, not its semantic validity. Intersection does not mean merge at runtime; it is a static requirement.',
'Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.',
'How do discriminated unions and the never type support exhaustive handling?',
'A discriminated union shares a literal property whose value identifies each variant. Control-flow analysis narrows the current branch. Assigning the remaining value to never makes missing variants a compile-time error.',
'Unions represent values satisfying at least one member type; intersections require satisfying all constituent types. Narrowing can use typeof, instanceof, in, equality checks, user-defined predicates and discriminants. Exhaustiveness is a maintainability technique, not runtime schema validation.',
['What is a discriminant?','When can intersection properties conflict?','What does never represent?','Does a user-defined type predicate validate data automatically?']),
'interfaces-type-aliases-and-structural-typing':('Interfaces, type aliases and structural typing',
'TypeScript generally checks compatibility structurally: a value is assignable when it has the required shape, subject to special rules such as excess-property checks for fresh object literals. Interfaces can be reopened through declaration merging; type aliases can name unions, primitives, tuples and mapped types.',
"interface Identified { id: string }\ninterface Audited extends Identified { createdAt: Date }\ntype ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };\nconst record = { id: 'r-1', createdAt: new Date(), internalFlag: true };\nconst audited: Audited = record;\nconst outcome: ApiOutcome<Audited> = { ok: true, data: audited };\nconsole.log(outcome.ok, audited.id);",
'The variable has at least the members required by Audited, so the assignment is structurally compatible despite its additional property. The generic alias expresses a discriminated success/failure union that can be specialized for a payload type.',
'Excess-property checks are contextual checks, not exact-object or security guarantees. Declaration merging can unexpectedly augment public interfaces. Avoid treating compile-time shape compatibility as a sanitizer for untrusted JavaScript objects.',
'Compare interface extension with intersections; add an optional member and demonstrate a fresh-object excess-property diagnostic versus assignment through a variable.',
'What is structural typing, and when might an interface be preferable to a type alias?',
'Structural typing checks required members rather than nominal declaration identity. Interfaces are convenient for object contracts, extension and declaration merging; aliases can express unions, tuples and other type expressions.',
'Compatibility depends on member types and function variance rules, not merely property names. Excess-property checks catch likely mistakes on fresh literals but do not make object types exact. Module augmentation and declaration merging should be intentional and documented.',
['Does TypeScript use nominal typing by default?','What is declaration merging?','Why can a variable with extra properties be assignable?','How do type aliases represent unions?']),
'generics-and-reusable-type-safe-apis':('Generics and reusable type-safe APIs',
'Generics preserve relationships between input and output types instead of erasing them to any. Constraints state the minimum capabilities required; defaults and inference improve ergonomics. A generic should model a real relationship, not add parameters that callers cannot meaningfully determine.',
"function first<T>(items: readonly T[]): T | undefined {\n  return items[0];\n}\nfunction getByKey<T, K extends keyof T>(value: T, key: K): T[K] {\n  return value[key];\n}\nconst account = { id: 'a-1', enabled: true };\nconst id = getByKey(account, 'id'); // string\nconst enabled = getByKey(account, 'enabled'); // boolean\nconsole.log(first([1, 2]), id, enabled);",
'T is inferred from the readonly array. K is constrained to keys of T, and indexed access T[K] ties the return type to the chosen key. The call sites retain precise string and boolean result types.',
'Generic constraints do not validate runtime values. Inference can choose wider types than intended; readonly inputs avoid accidental mutation in the implementation but do not guarantee deep immutability. Avoid unsound casts to force a generic relationship.',
'Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.',
'How do generic constraints and keyof preserve relationships in reusable APIs?',
'Generics parameterize a type relationship. `K extends keyof T` limits K to valid keys, and `T[K]` returns the property type associated with that key.',
'Inference derives type arguments from call-site evidence; constraints restrict the legal set but do not necessarily determine one exact subtype. Generic APIs should preserve correlations between arguments and results. Runtime checks remain separate for external data.',
['What is the purpose of extends in a generic parameter?','How does T[K] work?','When would a generic default help?','Why is any usually weaker than a generic?']),
'classes-access-modifiers-and-abstract-classes':('Classes, access modifiers and abstract classes',
'Classes provide runtime constructors and prototype-based instance behavior. TypeScript adds static access modifiers, parameter properties, abstract members and implements checks. `private` and `protected` are normally compile-time restrictions; ECMAScript `#private` fields enforce runtime privacy.',
"abstract class Repository<T> {\n  protected abstract keyOf(value: T): string;\n  private readonly values = new Map<string, T>();\n  save(value: T): void { this.values.set(this.keyOf(value), value); }\n  find(key: string): T | undefined { return this.values.get(key); }\n}\ntype Product = { id: string; name: string };\nclass ProductRepository extends Repository<Product> {\n  protected keyOf(product: Product): string { return product.id; }\n}\nconst repo = new ProductRepository(); repo.save({ id: 'p-1', name: 'Pen' });\nconsole.log(repo.find('p-1')?.name);",
'The abstract class cannot be instantiated directly and requires subclasses to implement keyOf. The generic parameter preserves the stored value type. The private map is inaccessible through ordinary TypeScript-checked code outside the class.',
'TypeScript private is not equivalent to JavaScript #private runtime enforcement. Inheritance can create fragile base-class contracts. Abstract classes have runtime identity; interfaces do not. Prefer composition when subclassing adds coupling without a genuine substitutability relationship.',
'Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.',
'How do abstract classes, interfaces and private fields differ?',
'An abstract class is a runtime class that cannot be instantiated directly and can require subclass implementations. An interface is erased and describes a static contract. TypeScript private/protected restrict access in type checking; ECMAScript #private provides runtime field privacy.',
'Class inheritance combines runtime prototype behavior with static checking. Abstract members define required subclass behavior. TypeScript access modifiers do not automatically become runtime security controls; emitted output and target settings affect downlevel representation.',
['Can an interface contain runtime implementation?','What does implements check?','How does #private differ from private?','When is composition preferable to inheritance?']),
'modules-declaration-files-and-module-resolution':('Modules, declaration files and module resolution',
'An import/export makes a file a module under TypeScript module detection rules. Module resolution maps specifiers to source files or declarations according to settings such as moduleResolution, package exports and file extensions. Declaration files describe types for JavaScript modules; they do not implement runtime code.',
"// math.ts\nexport function multiply(a: number, b: number): number { return a * b; }\n\n// app.ts\nimport { multiply } from './math.js';\nconst total: number = multiply(6, 7);\nconsole.log(total);\n\n// In NodeNext projects, the package type, emitted extension and Node's\n// runtime resolver must agree; a .d.ts file alone cannot create a module.",
'The import specifier is resolved by the configured TypeScript module resolver and must remain valid for the target runtime after emission. The declaration of multiply is inferred from its implementation and exported to consumers.',
'Editor resolution success does not guarantee Node/browser runtime resolution. CommonJS and ESM differ; package.json exports, type, conditions and file extensions matter. Ambient declarations can lie about runtime behavior if not kept in sync.',
'Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.',
'What role do declaration files and moduleResolution play, and why is type resolution not runtime loading?',
'Declaration files provide compile-time descriptions of module exports. moduleResolution determines how TypeScript finds source or declaration files, while the runtime independently resolves and loads emitted JavaScript according to its module system and package configuration.',
'Module kind and module resolution are related but distinct compiler settings. NodeNext models Node ESM/CommonJS rules using package metadata and extensions. Bundler resolution models bundler-oriented behavior. A declaration file contributes types only; it does not provide executable implementation.',
['What is the difference between .ts and .d.ts?','How does package.json type affect Node?','Why can a compile succeed but runtime import fail?','When should moduleResolution be Bundler?']),
'typescript-setup-compiler-and-project-configuration':('TypeScript setup, compiler and project configuration',
'The compiler configuration defines the source set, language target, module model, strictness, library declarations and output behavior. A tsconfig file is a reproducibility contract. `tsc file.ts` and `tsc -p` do not use project configuration in the same way; verify the exact invocation used by CI.',
"// tsconfig.json\n{\n  \"compilerOptions\": {\n    \"target\": \"ES2022\", \"module\": \"NodeNext\",\n    \"moduleResolution\": \"NodeNext\", \"strict\": true,\n    \"noEmitOnError\": true, \"outDir\": \"dist\"\n  },\n  \"include\": [\"src/**/*.ts\"]\n}\n// Reproducible project check: npx tsc --project tsconfig.json --noEmit",
'The target controls emitted syntax, module settings define the module contract, strict enables a family of stronger checks, and noEmitOnError prevents output when diagnostics exist. The command explicitly selects the project configuration.',
'Compiler defaults change across versions; pin TypeScript and runtime versions. `lib` controls ambient platform declarations, not polyfills. `skipLibCheck` trades checking dependency declarations for speed and should be a conscious decision. Build tools may override or bypass tsc.',
'Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.',
'Why should a TypeScript project pin its compiler and invoke tsc with an explicit project?',
'Compiler version and tsconfig jointly determine diagnostics and emitted output. An explicit project invocation makes the selected configuration and source set clear; CI should use the lockfile-installed compiler rather than an unpinned global binary.',
'Target, module, moduleResolution, lib, strictness and emit settings control different parts of the build. A type checker does not automatically bundle, polyfill or execute code. Reproducibility requires a pinned toolchain, deterministic package install and recorded commands.',
['Does target install missing runtime APIs?','What does lib control?','What is the difference between tsc -p and tsc file.ts?','When can skipLibCheck hide incompatibilities?']),
'compiler-options-build-and-project-references':('Compiler options, build and project references',
'Project references split a codebase into dependency-aware TypeScript projects. Referenced projects generally expose declaration outputs to dependents; composite projects enable build-system constraints and incremental metadata. `tsc --build` orchestrates referenced projects and can reuse up-to-date outputs.',
"// tsconfig.json at solution root\n{\n  \"files\": [],\n  \"references\": [{ \"path\": \"./packages/core\" }, { \"path\": \"./apps/web\" }]\n}\n// packages/core/tsconfig.json should enable composite and define its outputs.\n// apps/web/tsconfig.json references ../packages/core.\n// Build the graph: npx tsc --build --verbose",
'The root config describes a project graph rather than compiling every source file itself. The build mode follows references in dependency order and reports which projects need rebuilding.',
'Project references do not replace package-manager dependency declarations or runtime bundling. Stale generated declarations can mislead consumers if build ordering is bypassed. Incremental metadata is a cache, not a source of truth; clean builds remain necessary in CI.',
'Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.',
'How do project references and tsc --build help scale a TypeScript monorepo?',
'Project references define dependencies between TypeScript projects. Build mode processes the graph in dependency order and can reuse incremental outputs, while composite projects produce the metadata and declarations required for reliable references.',
'Use references to establish explicit compile-time boundaries and reduce whole-repository rebuilds. Keep package/runtime dependencies explicit, ensure declaration outputs correspond to current source, and validate both clean and incremental builds. A successful referenced build does not deploy or bundle the application.',
['What does composite enable?','Why do consumers use declaration outputs?','What is the role of tsbuildinfo?','Why run a clean CI build as well as incremental builds?']),
'conditional-mapped-and-template-literal-types':('Conditional, mapped and template literal types',
'Conditional types select a type based on assignability; mapped types transform each property in a key union; template literal types construct string-literal patterns. These features enable expressive APIs but can become expensive or difficult to understand when deeply nested or distributive over large unions.',
"type Element<T> = T extends readonly (infer U)[] ? U : T;\ntype Optional<T> = { [K in keyof T]?: T[K] };\ntype EventName<T extends string> = `on${Capitalize<T>}`;\ntype Item = Element<readonly { id: string }[]>;\ntype Draft = Optional<{ id: string; title: string }>;\ntype SaveEvent = EventName<'save'>; // 'onSave'\nconst draft: Draft = { title: 'notes' };\nconst event: SaveEvent = 'onSave';\nconsole.log(draft, event);",
'The conditional type infers the array element type; the mapped type iterates over keys and makes each property optional; the template literal combines a prefix with a capitalized string literal. These are compile-time transformations only.',
'Conditional types distribute over unions when the checked type parameter is naked on the left of extends. Wrapping both sides in tuples suppresses distribution. Recursive and cross-product template types can increase compiler work substantially.',
'Add a union input and inspect distributive behavior. Then use `[T] extends [U]` to make the check non-distributive. Keep generated public types readable with named helper aliases.',
'What does distributive conditional typing mean, and how do mapped types transform object properties?',
'A conditional type distributes over a union when its checked type is a naked type parameter. A mapped type iterates over keys such as keyof T and computes a property type for each key.',
'Conditional types use assignability to choose a branch and can infer components with infer. Mapped types can add/remove readonly or optional modifiers. Template literal types form unions of string patterns. These operations are erased and should not be mistaken for runtime transformations.',
['How can you suppress distributive behavior?','What does infer bind?','How do mapped modifiers work?','Why can recursive type-level computation hurt editor performance?']),
'utility-types-and-type-level-programming':('Utility types and type-level programming',
'Built-in utility types transform existing types: Partial and Required adjust optionality, Pick and Omit select keys, Record builds keyed maps, and ReturnType/Parameters inspect function signatures. They are compile-time operators; they do not clone, validate or transform runtime objects.',
"type Account = { id: string; email: string; displayName?: string; active: boolean };\ntype AccountPatch = Partial<Pick<Account, 'email' | 'displayName' | 'active'>>;\ntype PublicAccount = Omit<Account, 'active'>;\ntype Flags = Record<'canRead' | 'canWrite', boolean>;\nconst patch: AccountPatch = { active: false };\nconst flags: Flags = { canRead: true, canWrite: false };\nconsole.log(patch, flags);",
'Pick selects the editable subset, Partial makes its selected properties optional, Omit removes a key from the public view, and Record requires both named boolean flags. The original Account type remains unchanged.',
'Partial is shallow and may be too permissive for patch APIs; distinguish omitted properties from explicit undefined/null. Utility types do not sanitize serialized data. Deep utility types can have surprising interactions with unions and index signatures.',
'Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.',
'How do utility types improve API contracts, and why do they not perform runtime validation?',
'Utility types derive new static types from existing ones. For example, Pick selects keys, Partial makes properties optional and Record defines a key-to-value mapping. They do not change runtime data or validate incoming payloads.',
'Utility types reduce duplication but should express domain intent rather than merely compress syntax. A patch contract needs explicit semantics for omitted, undefined and null values. Use runtime validation and deliberate merge logic at the API boundary.',
['What is the difference between Pick and Omit?','Is Partial recursive?','What does Record<K,V> express?','How do you distinguish omission from explicit null in a PATCH request?']),
'javascript-interoperability-and-runtime-validation':('JavaScript interoperability and runtime validation',
'TypeScript declarations describe expected values but are erased from emitted JavaScript. Data arriving from JSON, JavaScript libraries, browser storage or network responses is not made safe by an interface or assertion. Treat external values as unknown, validate their runtime shape and only then convert them into trusted domain values.',
"type Profile = { id: string; displayName: string };\nfunction parseProfile(input: unknown): Profile {\n  if (typeof input !== 'object' || input === null) throw new TypeError('profile must be an object');\n  const value = input as Record<string, unknown>;\n  if (typeof value.id !== 'string' || value.id.length === 0) throw new TypeError('id is required');\n  if (typeof value.displayName !== 'string') throw new TypeError('displayName must be a string');\n  return { id: value.id, displayName: value.displayName };\n}\nconst parsed = parseProfile(JSON.parse('{\"id\":\"p-1\",\"displayName\":\"Ari\"}') as unknown);\nconsole.log(parsed.id);",
'The only assertion is to a dictionary of unknown values after confirming a non-null object. Every required property is then checked at runtime and a fresh Profile object is constructed, preventing unvalidated extra fields from silently becoming trusted domain state.',
'`typeof null` is object, arrays also satisfy object checks, and property accessors/proxies can have side effects. Add explicit array rejection where needed, bound string lengths, validate nested arrays and catch JSON.parse syntax errors. Static predicates can be dishonest if their implementation is incomplete.',
'Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.',
'Why can an interface or type assertion not validate JSON at runtime?',
'TypeScript types are erased during compilation. JSON.parse and external JavaScript can produce values that violate declared interfaces. Runtime checks must establish the required properties before constructing a trusted domain value.',
'A robust boundary accepts unknown, validates object/null/array distinctions and every required field, applies length/range constraints, and returns a new typed value or a controlled error. Runtime schema libraries can centralize this policy, but their schema and dependency versions also require testing.',
['Why is JSON.parse unsafe as a typed boundary?','What is the difference between a type guard and a type assertion?','Why construct a fresh domain object?','How should nested arrays and size limits be validated?'])
}
# exact official handbook sections, with runtime validation explicitly completed using TS docs + MDN JSON docs
SOURCES={
'everyday-types-and-type-inference':[('Everyday Types','https://www.typescriptlang.org/docs/handbook/2/everyday-types.html','The primitives; arrays; any; type annotations; inference; unknown; type assertions')],
'functions-object-types-and-arrays':[('More on Functions','https://www.typescriptlang.org/docs/handbook/2/functions.html','Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks'),('Object Types','https://www.typescriptlang.org/docs/handbook/2/objects.html','Property modifiers; optional properties; readonly properties; excess property checks; index signatures')],
'unions-intersections-and-narrowing':[('Narrowing','https://www.typescriptlang.org/docs/handbook/2/narrowing.html','typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness'),('Unions and Intersections','https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types','Union types and intersection types')],
'interfaces-type-aliases-and-structural-typing':[('Object Types','https://www.typescriptlang.org/docs/handbook/2/objects.html','Type aliases; interfaces; extending; intersection types; excess property checks'),('Type Compatibility','https://www.typescriptlang.org/docs/handbook/type-compatibility.html','Structural typing; compatibility; function parameter and return compatibility')],
'generics-and-reusable-type-safe-apis':[('Generics','https://www.typescriptlang.org/docs/handbook/2/generics.html','Generic functions; inference; constraints; keyof; generic parameter defaults')],
'classes-access-modifiers-and-abstract-classes':[('Classes','https://www.typescriptlang.org/docs/handbook/2/classes.html','Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields')],
'modules-declaration-files-and-module-resolution':[('Modules','https://www.typescriptlang.org/docs/handbook/2/modules.html','Module detection; imports and exports; module resolution; package exports and conditions'),('Declaration Files','https://www.typescriptlang.org/docs/handbook/2/type-declarations.html','Declaration files; ambient modules; publishing declarations')],
'typescript-setup-compiler-and-project-configuration':[('TSConfig Reference','https://www.typescriptlang.org/tsconfig/','Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation')],
'compiler-options-build-and-project-references':[('Project References','https://www.typescriptlang.org/docs/handbook/project-references.html','References; composite; declaration outputs; build mode; incremental build; clean builds')],
'conditional-mapped-and-template-literal-types':[('Creating Types from Types','https://www.typescriptlang.org/docs/handbook/2/types-from-types.html','Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping')],
'utility-types-and-type-level-programming':[('Utility Types','https://www.typescriptlang.org/docs/handbook/utility-types.html','Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts')],
'javascript-interoperability-and-runtime-validation':[('Everyday Types','https://www.typescriptlang.org/docs/handbook/2/everyday-types.html','unknown; any; type assertions; type guards and static-only type semantics'),('Narrowing','https://www.typescriptlang.org/docs/handbook/2/narrowing.html','Runtime typeof, in, equality and user-defined type guards'),('JSON.parse','https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse','JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation')]
}
def esc(s): return s.replace('\\','\\\\').replace("'","''")

def interview_fields(body):
    """Extract structured fields from the DRAFT interview guide Markdown."""
    def take(headings, stops, label):
        candidates = [(body.find(heading), heading) for heading in headings if body.find(heading) >= 0]
        if not candidates:
            raise ValueError(f'interview Markdown is missing {label}')
        position, heading = min(candidates, key=lambda item: item[0])
        start = position + len(heading)
        endings = [body.find(stop, start) for stop in stops]
        endings = [end for end in endings if end >= 0]
        end = min(endings) if endings else len(body)
        value = body[start:end].strip()
        if not value:
            raise ValueError(f'interview Markdown has an empty {label}')
        return value

    question = take(('## Interview question\n', '## Core question\n'),
                    ('## Short answer\n',), 'question')
    short = take(('## Short answer\n',), ('## Detailed answer\n',), 'short answer')
    detailed = take(('## Detailed answer\n',),
                    ('## Example to discuss\n', '## SQL to reason about\n', '## Code to reason about\n'),
                    'detailed answer')
    follow = take(('## Follow-up questions\n',),
                  ('## Evaluation rubric\n', '## Practical scenario\n'), 'follow-up questions')
    intent = take(('## Evaluation rubric\n',),
                  ('## Verification and safety gates\n', '## Dialect and safety boundary\n',
                   '## Source sections checked\n', '## Source sections pending\n',
                   '## Source research\n', '\n---\nStatus: DRAFT'),
                  'interviewer intent')
    fence = chr(96) * 3
    opening = body.find(fence)
    if opening < 0:
        raise ValueError('interview Markdown is missing its code example')
    language_end = body.find('\n', opening + len(fence))
    closing = body.find('\n' + fence, language_end + 1)
    if language_end < 0 or closing < 0:
        raise ValueError('interview Markdown contains an unterminated code example')
    code_language = body[opening + len(fence):language_end].strip()
    code_example = body[language_end + 1:closing].strip()
    if not code_language or not code_example:
        raise ValueError('interview Markdown code example is empty')
    return question, short, detailed, follow, intent, code_language, code_example
def slugid(kind, slug): return f'{slug}-{kind}'
statements=[]; mapping={}
for slug,(title,concept,code,why,boundary,exercise,question,short,detailed,follow) in TOPICS.items():
    refs=SOURCES[slug]; mapping[slug]=[{'title':a,'url':b,'section':c} for a,b,c in refs]
    common='\n\n## Source sections checked\n'+'\n'.join(f'- [{a}]({b}) — {c}.' for a,b,c in refs)+f'\n\nSource-location research checked on {DATE}. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.\n'
    docs={
      'reference':f'# {title} in TypeScript\n\n## Core contract\n{concept}\n\n## Worked example\n```typescript\n{code}\n```\n\n## Why the example works\n{why}\n\n## Boundaries and failure modes\n{boundary}\n\n## Common mistakes\n- Confusing compile-time types with runtime validation.\n- Ignoring compiler options and the exact runtime/module host.\n- Using assertions to silence a diagnostic without proving the invariant.\n\n## Engineering checklist\n- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.\n- Test valid, boundary and invalid values at external boundaries.\n- Keep compiler, bundler, module loader and runtime responsibilities distinct.\n- Capture exact code hashes and trusted-runner evidence before publication.\n\n## Review prompts\n- Which facts are static and which execute at runtime?\n- Which compiler setting changes this result?\n- What malformed input or compatibility boundary is not covered?'+common,
      'tutorial':f'# Practical lab: {title}\n\n## Measurable outcome\nExplain and implement the core contract: {concept}\n\n## Prerequisites\nNode.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.\n\n## Starter code\n```typescript\n{code}\n```\n\n## Guided investigation\n1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.\n2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.\n3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.\n4. Apply the extension exercise: {exercise}\n5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.\n6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.\n\n## Failure and boundary analysis\n{boundary}\n\n## Verification matrix\n| Case | Probe | Evidence |\n|---|---|---|\n| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |\n| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |\n| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |\n\n## Extension exercise\n{exercise}\n\n## Evidence to capture\n- Exact TypeScript source and SHA-256\n- Compiler/runtime versions, tsconfig and package-lock hash\n- Exact compile and execution commands, stdout, stderr and exit codes\n- Valid, boundary and invalid automated assertions\n- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval'+common,
      'interview':f'# {title} — TypeScript interview guide\n\n## Core question\n{question}\n\n## Short answer\n{short}\n\n## Detailed answer\n{detailed}\n\n## Code to reason about\n```typescript\n{code}\n```\n\n## Follow-up questions\n'+'\n'.join(f'{i}. {q}' for i,q in enumerate(follow,1))+f'\n\n## Practical scenario\n{exercise}\n\n## Evaluation rubric\nA strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.'+common}
    for kind,body in docs.items():
      body += f"\n---\nStatus: DRAFT\nLanguage: TypeScript\nVersion baseline: {TS}\nPrimary source: {refs[0][1]}\nSource sections: mapped; editorial review pending.\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\n"
      (LIB/slug/(kind+'.md')).write_text(body,encoding='utf-8')
      table={'reference':'language_reference_articles','tutorial':'tutorials','interview':'interview_questions'}[kind]
      content_slug=slugid(kind,slug)
      if kind == 'interview':
        question_text, short_text, detailed_text, follow_text, intent_text, code_language, code_example = interview_fields(body)
        statements.append(f"UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='{esc(title)} — TypeScript interview', x.question_text='{esc(question_text)}', x.short_answer='{esc(short_text)}', x.detailed_answer='{esc(detailed_text)}', x.follow_up_questions='{esc(follow_text)}', x.interviewer_intent='{esc(intent_text)}', x.code_language='{esc(code_language)}', x.code_example='{esc(code_example)}', x.status='DRAFT', x.review_status='DRAFT', x.code_verification_status='PENDING' WHERE l.slug='typescript' AND t.slug='{slug}' AND x.slug='{content_slug}' AND x.status='DRAFT' AND x.review_status='DRAFT';")
      else:
        statements.append(f"UPDATE {table} x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='{esc(title)} — TypeScript {kind}', x.content_markdown='{esc(body)}', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='{slug}' AND x.slug='{content_slug}' AND x.status='DRAFT' AND x.review_status='DRAFT';")
      for src_title,url,section in refs[:1]:
        statements.append(f"UPDATE learning_content_sources s SET s.source_title='{esc(src_title)}', s.source_url='{esc(url)}', s.source_section_hint='{esc(section)}', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='{kind.upper()}' AND s.content_id=(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='{content_slug}') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';")
# Source records are updated once per content record using primary source; preserve secondary refs in markdown/mapping.
migration=ROOT/'backend/src/main/resources/db/migration/V44__author_typescript_learning_track.sql'
migration.write_text('SET NAMES utf8mb4;\n\n'+'\n\n'.join(statements)+'\n',encoding='utf-8')
map_path=ROOT/'content/typescript-track-source-mapping-v1.json'
map_path.write_text(json.dumps({'revision':'typescript-track-source-mapping-v1','language':'TypeScript','sourceEdition':TS,'accessedOn':DATE,'topicCount':12,'status':'ALL_TOPICS_EXACT_SOURCE_SECTIONS_IDENTIFIED_EDITORIAL_REVIEW_PENDING','topics':mapping,'notes':'Official source sections mapped for all 12 topics. Independent review and trusted-runner verification remain pending.'},indent=2)+'\n',encoding='utf-8')
revision={'revision':'typescript-track-revision-v1','language':'TypeScript','topicsAuthored':12,'topicCount':12,'contentRecordsAuthored':36,'sourceSectionsMapped':12,'contentStatus':'DRAFT','publicationStatus':'NOT_PUBLISHED','editorialReviewStatus':'PENDING_INDEPENDENT_REVIEW','trustedRunnerExecution':'PENDING','migration':migration.name,'migrationStatus':'STATIC_SQL_ONLY','updateStatements':len(statements),'mysqlFlywayExecution':'NOT_RUN'}
(ROOT/'content/typescript-track-revision-v1.json').write_text(json.dumps(revision,indent=2)+'\n',encoding='utf-8')
print(f'Authored {len(TOPICS)} TypeScript topics / 36 records; {len(mapping)} source maps; V44 {len(statements)} guarded UPDATE statements; no inserts/deletes/schema changes.')
