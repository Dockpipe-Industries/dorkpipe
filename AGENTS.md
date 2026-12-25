# DorkPipe agent guide

DorkPipe owns the agentic package/harness and separate MCP package. It consumes generic Dockpipe primitives. AI features, including knowledge/context, chat and model integrations, belong to DorkPipe and contribute to the existing DockPipe app, CLI and unified MCP gateway. They do not define a separate DockPipe AI app/package; this integration remains backlog work pending direction review.

Read `packages/dorkpipe/README.md`, `README-dorkpipe-workflows.md` beside it and affected package manifests/helpers/tests for orchestration; `packages/dorkpipe-mcp/README.md` for MCP. Extraction evidence is in `README.md`, `MIGRATION-SOURCES.json` and `EDITOR-MIGRATION-SOURCES.json`.

Preserve `dorkpipe`/`dorkpipe.mcp` identities and relative layouts. Package logic stays in package YAML/assets/scripts/helpers. DockPipe and PipeLang own their respective VS Code extensions. Keep editor migration records as historical provenance. Preserve provider-neutral contracts, approval evidence and runtime-owned session lifecycle. Workflows must improve quality, safety, cost, review effort or rerun value over one strong direct worker.

A pinned Go compatibility SDK builds/tests the helpers independently; verified source hooks consume prepared artifacts; the earlier private package feed was qualified; this public source transition requires new hosted qualification. Read `WORKFLOWS.md` and `tooling/go_candidate.py` for the candidate contract. Do not conceal dependencies behind sibling paths or retire originals from compilation alone. Preserve inherited Apache-2.0 and provenance; private visibility does not alter inherited rights.

## Working rules

- Default: `gpt-6.1-sol`, Medium reasoning. Use bounded subagents for useful independent work with explicit ownership/checks; avoid overlapping edits or expensive fanout. Escalate difficult seams only when a stronger model likely lowers total cost or rework.
- Inspect instructions and read-only Git state first. Preserve staged, unstaged, untracked and unrelated work. Git lifecycle uses runtime session actions; no raw Git mutations. Commit, push, publication, hosted dispatch and live startup require user authorization.
- Initialize the root with `dockpipe init`, preserving existing files. Run `dockpipe --workflow-file workflows/check/config.yml`; use declared root `build`/`test` workflows for builds/tests. Inspect their `workflows/<name>/config.yml`. Workflow = what, runtime = where, resolver = tool/profile, strategy = lifecycle. Keep scripts/assets workflow-owned; reuse existing helpers. Validate changed YAML with `dockpipe workflow validate <path>`.
- Follow local architecture and readable code conventions. Preserve ABI, errors/cancellation and performance contracts. Keep generated outputs ignored and credentials as references. Verify sandbox capabilities; never bypass restrictions.
- Preserve blank lines between logical sections. Do not compress or remove spacing that aids readability.
- Report changed areas, checks, skips, artifacts and limits. Distinguish scaffold/local/offscreen, installed-SDK/native-interactive and hosted/release proof. Update canonical docs without duplicate guidance.

The pinned DockPipe bootstrap uses explicit root workflow files: `dockpipe --workflow-file workflows/check/config.yml` and the corresponding file for other root workflows. This avoids the older named-workflow asset lookup issue; preserve package-local workflow assets. Qualify named execution when upgrading the CLI lock.

Controlled consumers pin released dependency versions and artifact checksums; GitHub Actions use verified full commit SHAs. Upgrade the committed pin and qualify affected consumers together. Do not silently select latest, a branch tip or sibling source in release builds.

## Feature backlog ownership

Read [docs/agents/task-index.yaml](docs/agents/task-index.yaml) for DorkPipe-owned feature work.
DORK-001 owns the new optional knowledge/graph/context initiative; DockPipe owns generic CLI/UI/MCP
extension contracts. Preserve the extraction and current package compatibility. The target single
gateway integration is backlog work, not a claim that the existing separate MCP package is retired.

Repository ownership: this public repository owns reusable DorkPipe packages, MCP and the DORK-001/DORK-002 feature backlog. The original repository
was renamed to private `dorkpipe-platform`; its history and frozen releases remain there.
Website/platform and private integrations stay separate. See REPOSITORY-MIGRATION.json
for provenance. The public Go SDK is pinned independently; native SDKs are excluded.
Finish the direction audit and qualified staging checkpoint before new feature work.

For dependent pull or merge requests, use `dockpipe-pr-stacks` from `dockpipe-skills`
to verify the chain, number its layers, and show the final landing branch.

Agent guidance routes through [docs/agents/index.yaml](docs/agents/index.yaml).
Dockpipe and PipeLang own their language extensions; historical extraction records
do not restore those implementations here.

## Parameter wrapping and method documentation

- When a method or function declaration wraps, keep the first parameter on the
  declaration line. Put each remaining parameter on its own line, indented one
  level from the declaration. Follow language syntax and any required formatter.
- Use language-native documentation comments for public methods and functions,
  such as `///` XML comments in C#. Document private helpers the same way when
  callers need to know about a deadline, a side effect, or a failure condition.
  Describe the contract and meaningful parameters, results, cancellation, and
  failure behavior where they affect callers.

## Structured data and JSON

Apply this rule to authored code, tests, fixtures, and build tooling.

- Use typed request, response, and configuration models for structured data.
  Serialize and parse them through the language's standard library or the
  repository's existing codecs.
- In PipeLang, use `json(...) Record` and the generated codecs for stable
  schemas. Use `JsonNode` for genuinely dynamic payloads and the SDK JSON
  writer for dynamic structures.
- Use serializers or codecs to produce JSON. Compare decoded values in tests.
  Never assemble JSON through string concatenation, interpolation, or
  handwritten escaping outside intentional raw test fixtures.
- Tests may use or generate raw JSON when they deliberately exercise malformed
  input, exact wire bytes, protocol framing, or a size or streaming limit.
  Document the property or threshold under test and why the fixture needs
  control of the raw input.

## External Code Reviews

- Always create pull requests in draft mode.
- Never mark a pull request as ready for review.
- Never trigger CodeRabbit reviews or re-reviews.
- Address existing CodeRabbit findings when instructed.
- Only a human may authorize an external review.
