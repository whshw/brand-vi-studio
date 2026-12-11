# Lightweight evaluation baseline

This directory protects quality without turning normal brand work into a test exercise.

## Two operating modes

### Project mode (default)
For ordinary users and active client projects:
- Reuse the project profile and confirmed decisions.
- Ask only the next 1–3 questions that materially affect the design.
- Run the quick smoke checklist internally; do not ask users to fill benchmark forms.
- Do not run the full Golden Set unless the user requests it or shared Skill behavior changed.
- Keep evaluation invisible unless a blocker, important assumption or approval is needed.

### Maintainer mode
For changes to shared workflows, rubric, prompts, tools or release candidates:
- Run the lightweight regression set in `regression.md`.
- Record failures and compare with the previous baseline.
- Change the test set only with a documented reason.
- Human-review subjective visual outcomes.

## Dataset scope
The initial Golden Set contains eight representative scenarios. It is a small regression baseline, not a claim of comprehensive coverage or a collection of approved design references. Cases specify expected behavior and failure signals, not one "correct" visual answer.

## Scoring
Use deterministic checks for objective requirements (required fields, file structure, SVG XML, exact text where applicable). Use rubric-based human review for subjective qualities. Model-generated scores are advisory until calibrated against human judgments.

## Evidence
Every run should record Skill commit, rubric version, case-set version, tool/model when known, pass/fail, short rationale and unresolved issues. Do not compare scores across changed rubrics or materially different model/tool configurations as if they were directly equivalent.
