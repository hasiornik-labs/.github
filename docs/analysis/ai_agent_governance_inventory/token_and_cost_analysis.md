# Token and Cost Analysis

No token savings, cost reduction or performance improvement is claimed. This task did not run billable AI capability probes and did not have platform telemetry.

## Approved design allocation

DEC-AI-0-002 approves the following design targets. They cover framework-controlled instructions only; they are not measured consumption and are not provider limits.

| Component | STANDARD target tokens |
|---|---:|
| Root `AGENTS.md` | 1000 |
| Selected specialist role | 600 |
| Repository profile | 250 |
| Platform adapter | 150 |
| Total | 2000 |

| Execution class | Framework instruction budget |
|---|---:|
| ECO | 1000 tokens |
| STANDARD | 2000 tokens |
| EXPERT | 4000 tokens |

The budget excludes global user instructions, provider/system instructions, task prompts, source files, tool results and conversation history. Those categories must be reported separately when measurable. Generated adapters must reference canonical content rather than duplicate it.

## Method and controls

Estimate framework tokens using the selected provider tokenizer where available; otherwise record the tokenizer/version and a reproducible UTF-8 tokenization approximation. Report input categories separately and retain the measurement manifest. Mandatory instructions and required verification must never be truncated to satisfy a target. A budget exception requires recording the task, reason, actual estimate, approving owner and revised class; repeated exceptions require escalation.

Controlled runtime benchmarks are deferred to AI.7, with verification and regression tests in AI.8. Future acceptance requires a fixed benchmark set, identical repository revision, recorded instruction categories, token/context/request/credit measures, quality criteria, and raw result files. No savings claim is valid without that evidence.

## Cost drivers

| Driver | Expected effect | Measurement needed |
|---|---|---|
| Automatically loaded root instructions | Fixed overhead on applicable sessions | Input-token telemetry by platform/surface |
| Duplicate policy in AGENTS, Copilot instructions and prompts | Repeated context and conflict risk | Deduplicated text inventory and token count |
| Deep repository inspection | Larger context and longer task | File-read manifest, input/output tokens, task outcome |
| Specialist selection | Can reduce irrelevant context; can add role overhead | Same-task A/B comparison by selected profile |
| Progressive skill loading | Defers detailed instructions until relevant | Startup vs activated skill token counts |
| Context reuse | May reduce repeated reads in a session | Session trace and repeated-file count |
| Deterministic tooling | Reduces AI calls for scanning/reporting | Tool-call count and equivalent AI-task baseline |
| Subscription accounting | May be measured as allowance/credits rather than raw tokens | Platform usage dashboard; do not infer from token count |

## Proposed targets for owner approval

These are targets to measure in AI.7, not results:

1. Apply the approved ECO/STANDARD/EXPERT token targets and STANDARD component allocation.
2. Eliminate exact duplicate normative paragraphs across layers.
3. Load detailed references only after a skill/profile trigger.
4. Reduce repeated file reads by 30% on a defined benchmark task, subject to owner approval and measurement evidence.
5. Compare fixed, bounded delegation variants only when explicitly authorized in AI.7; record quality, duration, tool calls and usage telemetry.
6. Require a report that distinguishes tokens, context size, requests, credits and subscription allowance.

## Accounting boundary

Tokens are units processed by a model; context size is the active prompt/context capacity; requests are platform operations; credits are a billing/usage mechanism; subscription limits are plan-level allowances. They are not interchangeable. OpenAI documents shared ChatGPT/Codex usage and a Settings > Usage surface. Copilot Pro plan limits and the local account's current balance remain NOT VERIFIED.
