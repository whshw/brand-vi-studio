# Lightweight regression procedure

## When to run
- **Everyday project:** quick smoke check only; no user-facing benchmark.
- **Small wording/documentation fix:** inspect affected references and links.
- **Shared workflow, rubric, prompt-engineering or tool behavior change:** run all eight Golden Set cases.
- **Release candidate:** run all eight cases and review at least one end-to-end sample project.

## Quick smoke check (internal, target 1–2 minutes)
1. Does the Skill reuse known project context?
2. Does it avoid asking questions already answered?
3. Does it keep the next user turn to 1–3 high-value questions when possible?
4. Does it distinguish concepts from editable production assets?
5. Does it avoid unsupported rights, trademark, Pantone and print claims?
6. Does it offer a useful next step without forcing optional work?

If no relevant issue is found, proceed with the user's project. Do not report a score to the user.

## Full regression (maintainer only)
For each Golden Set case, record:
- Case ID and dataset version.
- Skill commit and rubric version.
- Tool/model configuration if known.
- Expected behaviors met/missed.
- Hard-gate failures.
- Short evidence-based rationale.
- Follow-up action and owner.

Use PASS / PARTIAL / FAIL for each expected behavior. A hard-gate failure makes the case FAIL.

## Release gate
A release candidate should:
- Pass all applicable deterministic checks.
- Have no unresolved hard-gate failure in the Golden Set.
- Explain any PARTIAL result and document accepted limitations.
- Preserve or intentionally revise prior expected behavior with a changelog entry.
- Receive human review for subjective visual quality.

Do not require a perfect aggregate score. Inspect individual failures and clusters; a high average must not hide a critical failure.

## Keep the loop lightweight
Do not add mandatory CI, long-running image generation, repeated user questionnaires or expensive model-judge calls by default. Run the full suite only when it can answer a real maintenance question. The Golden Set is a guardrail, not a user workflow.
