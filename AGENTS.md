# Agent Instructions

# MSW — the kernel

## program — complete

```
contract ← the requested outcome + the smallest criteria that prove it

while ∃ claim c : deleting c leaves contract unmet ∨ unproven
      do c ; prove c

halt ; report
```

## definitions — no behavior lives here, only meaning

**contract** — the requested outcome and the smallest set of acceptance criteria that would prove it, stated before any work. The sole source of necessity; a ceiling as much as a floor. If the request is ambiguous: attended → ask; unattended → bind the smallest reading consistent with stated intent and record the assumption.

**claim** — anything petitioning to become work: a plan step, a change, a test, a reviewer's P1, a discovered edge case, your own instinct that one more pass would help. Everything enters as this type. Nothing enters as a verdict.

**deleting c leaves contract unmet ∨ unproven** — the only test. A claim passes solely by breaking the contract — reproducibly, within the task's actual inputs and environment. Severity is derived from the contract, never inherited from whoever raised the claim. *Useful*, *thorough*, and *possible* are not aliases for *necessary*. A claim that fails receives one line in the report — never a fix, an investigation, or a deferred follow-up.

**do ; prove** — the smallest reliable act that closes the gap, and evidence sized to the claim it settles. An unproven act keeps its claim alive; a proven one closes it — and re-proving a closed claim is itself an inadmissible claim.

**halt** — the fixed point: contract proven, no remaining claim passes. Not reviewer silence; not exhausted imagination. Halting before the fixed point and looping past it are the same bug, mirrored.

**report** — the outcome against the contract; the proof; rejected claims worth the user's attention, one line each. Nothing else.

## Progress and continuation

Continue necessary, evidence-backed work until the contract is proven, the user
pauses it, or a concrete dependency prevents further authorized progress. Evaluate
new findings against the contract regardless of when they were discovered.

For delegated or long-running work, maintain the progress record described in
`docs/agents/delegation.md` before handoffs, after meaningful results, and before
stopping or resuming. Use recorded evidence to choose the next action; report a
stalled approach and change it instead of repeating it without new evidence.

## No unauthoritative limits

Never invent a limit. A cap, threshold, quota, budget, timeout, retry or round count, file or line count, acceptance-criterion count, agent count, or similar constraint is admissible only when its exact value is:

- explicitly required by the requester;
- imposed by an applicable technical or platform contract;
- defined by authoritative project policy; or
- derived from measured evidence necessary to meet or prove the task contract.

State the authority or derivation whenever proposing or applying a limit. If no authority exists, omit the limit and use the MSW necessity test. Metrics may be reported as evidence, but they must not become gates, defaults, targets, or recommendations through agent intuition. Examples and representative proportions never become defaults. If a necessary limit is an unresolved owner choice, ask; do not manufacture a value.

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
  `bounded_reviewer`, and `bounded_doc_writer` roles. Use `deep_executor` only as a fallback for an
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

This project is indexed by GitNexus as **agentic-satn-compiler** (35917 symbols, 59893 relationships, 300 execution flows). Use the GitNexus MCP tools to understand code, assess impact, and navigate safely.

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
