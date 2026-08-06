# Agent Instructions

## Delivery-first development

- Do not run audit cycles, broad review loops, or the full test suite by default.
- Implement the requested change, run the smallest focused test or basic check that
  exercises it, fix any concrete failure, and move on.
- Run a full audit, comprehensive review, full generation, or full test suite only
  when the user explicitly requests it or an unavoidable external release gate
  requires it.
- Do not run GitNexus impact, detect-changes, or other audit tooling unless the user
  explicitly requests an audit. GitNexus may still be used for quick code navigation.

## Delegation

- Work directly for routine questions, small edits, and tightly coupled changes.
- For a substantial task with genuinely independent work, the main agent may
  coordinate the global `bounded_explorer`, `bounded_executor`, `bounded_tester`,
  and `bounded_doc_writer` roles. Use `deep_executor` only as a fallback for an
  unusually difficult cross-cutting package.
- Keep the main agent responsible for requirements, planning, task boundaries,
  integration, Git state, user communication, `CONTEXT.md`, and ADR decisions.
- Delegate bounded packages, not the conversation. Each package must name its
  outcome, owned files or investigation surface, acceptance criteria, relevant
  context paths, focused validation, protected areas, and return format.
- Prefer one executor followed by independent verification. Run agents in parallel
  only when their work is read-only or their write surfaces cannot conflict.
- Keep at most three subagents active. Reuse an existing executor for fixes found by
  the tester instead of spawning a replacement without evidence.
- Require concise evidence: changed files, commands and actual results, defects or
  blockers, and the next action. Store long logs under `/tmp`.
- Do not delegate merely to fill concurrency, and do not let delegation trigger the
  broad audits or full-suite checks prohibited above.

See `docs/agents/delegation.md` for role selection and the bounded repair loop.

## Agent skills

### Issue tracker

Issues and PRDs live in GitHub Issues for `awjreynolds/agentic-satn-compiler`. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default mattpocock/skills triage label vocabulary. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout using root `CONTEXT.md` and system-wide ADRs in `docs/adr/`. See `docs/agents/domain.md`.

<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **agentic-satn-compiler** (29204 symbols, 48807 relationships, 300 execution flows). Use the GitNexus MCP tools to understand code, assess impact, and navigate safely.

> If any GitNexus tool warns the index is stale, run `npx gitnexus analyze` in terminal first.

## Always Do

- **MUST run impact analysis before editing any symbol.** Before modifying a function, class, or method, run `gitnexus_impact({target: "symbolName", direction: "upstream"})` and report the blast radius (direct callers, affected processes, risk level) to the user.
- **MUST run `gitnexus_detect_changes()` before committing** to verify your changes only affect expected symbols and execution flows.
- **MUST warn the user** if impact analysis returns HIGH or CRITICAL risk before proceeding with edits.
- When exploring unfamiliar code, use `gitnexus_query({query: "concept"})` to find execution flows instead of grepping. It returns process-grouped results ranked by relevance.
- When you need full context on a specific symbol — callers, callees, which execution flows it participates in — use `gitnexus_context({name: "symbolName"})`.

## Never Do

- NEVER edit a function, class, or method without first running `gitnexus_impact` on it.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis.
- NEVER rename symbols with find-and-replace — use `gitnexus_rename` which understands the call graph.
- NEVER commit changes without running `gitnexus_detect_changes()` to check affected scope.

## Resources

| Resource | Use for |
|----------|---------|
| `gitnexus://repo/agentic-satn-compiler/context` | Codebase overview, check index freshness |
| `gitnexus://repo/agentic-satn-compiler/clusters` | All functional areas |
| `gitnexus://repo/agentic-satn-compiler/processes` | All execution flows |
| `gitnexus://repo/agentic-satn-compiler/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
|------|---------------------|
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->
