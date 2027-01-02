# Source Register

Access date for web sources: 2027-01-02 (Europe/Warsaw). URLs are recorded for auditability; platform behavior remains version/surface/plan dependent.

| ID | Source | Use | Evidence status |
|---|---|---|---|
| SRC-AI-001 | `AGENTS.md` | Repository guidance and protected baseline | VERIFIED LOCAL |
| SRC-AI-002 | `docs/implementation/documentation-validator.md` | Validator procedure and warning semantics | VERIFIED LOCAL |
| SRC-AI-003 | `config/documentation_validator/config.json` | Profile and disabled enforcement configuration | VERIFIED LOCAL |
| SRC-AI-004 | `.github/workflows/documentation-validator.yml` | CI warning-mode command and evidence handling | VERIFIED LOCAL |
| SRC-AI-005 | [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | Instructions, agents, skills and prompt-file locations | OFFICIAL WEB |
| SRC-AI-006 | [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions?tool=vscode) | Organization instruction conditions and support boundary | OFFICIAL WEB |
| SRC-AI-007 | [Custom agents](https://docs.github.com/en/copilot/concepts/customizations/custom-agents) | Agent profiles and scopes | OFFICIAL WEB |
| SRC-AI-008 | [Codex prompting guide](https://developers.openai.com/cookbook/examples/codex/prompting/readme) | AGENTS.md discovery and precedence | OFFICIAL WEB |
| SRC-AI-009 | [Using GPT-5.3-Codex](https://developers.openai.com/api/docs/guides/latest-model?gallery=open&galleryItem=trivia-quiz-game&model=gpt-5.3-codex) | Codex AGENTS.md loading and context behavior | OFFICIAL WEB |
| SRC-AI-010 | [Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) | Clients, usage, CLI/IDE and plan conditions | OFFICIAL WEB |
| SRC-AI-011 | [Shared ChatGPT and Codex usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) | Tokens, shared allowance and usage dashboard | OFFICIAL WEB |
| SRC-AI-012 | User-supplied preliminary inventory dated 2026-12-24 | Historical environment inputs | HISTORICAL / NOT FRESH |
| SRC-AI-013 | Local `~/.codex/AGENTS.md` and `~/.codex/config.toml` existence checks | Runtime detection only; private contents not copied | VERIFIED LOCAL METADATA |
| SRC-AI-014 | DEC-AI-0-002 and approved AI.0-R01 task | Token budget design targets | OWNER-SUPPLIED APPROVAL |
| SRC-AI-015 | External historical `AGENTS.md` v0.1.0 DRAFT supplied for Phase B inspection | 3800 bytes; SHA-256 `519b403ac15a16b54ffb4b5320c5441317e3e6ef1760886fbbdc25407f4e226f`; external, read-only, non-normative | VERIFIED EXTERNAL ARTIFACT |
| SRC-AI-016 | `output/reports/ai_agent_governance_inventory/validation-report.json` | Prior validator counts and enforcement status | VERIFIED RAW EVIDENCE |
| SRC-AI-017 | `output/reports/ai_agent_governance_inventory/command.txt`, `exit.txt`, `stdout.txt`, `stderr.txt` | Prior command and execution evidence | VERIFIED RAW EVIDENCE |
| SRC-AI-018 | `output/reports/ai_agent_governance_inventory/ai0_r02_phase_a/phase_a_execution_evidence.txt` | Phase A protected-baseline recovery evidence | VERIFIED RAW EVIDENCE |
| SRC-AI-019 | `final_evidence_closure_report.md` and `output/reports/ai_agent_governance_inventory/ai0_r02_final/` | Phase B closure, validator execution and archive manifest | GENERATED PHASE B EVIDENCE |
| SRC-AI-020 | [OpenAI Skills documentation](https://developers.openai.com/plugins/concepts/skills) | Skills as reusable workflow instructions/resources, metadata activation and MCP boundary | OFFICIAL WEB; ACCESSED 2027-01-02 |

## Missing or unavailable evidence

- Historical `AGENTS.md v0.1.0 DRAFT`: verified externally for size and checksum; retained outside the repository and not imported.
- Copilot organization settings, plan entitlement and usage balance: not inspected.
- ChatGPT Plus account settings, rollout state and usage balance: not inspected.
- GitHub server-side repository/org settings and permissions: not available in the clone.
- Root `AGENTS.md` remains the approved v0.1.0 baseline and is distinct from the external draft; the draft was inspected as analytical data only.
- Source review: SRC-AI-020 directly supports the documented Skills claim for CAP-016; it does not establish entitlement or local runtime activation.

## Claim traceability rule

Every row in `platform_capability_matrix.csv` names one or more source IDs. Official web sources support documented capability only; local checks support detection or verification only; owner inputs support decisions only. Entitlement and local functional verification remain separate fields and are not inferred from documentation.
