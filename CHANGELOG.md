# Changelog

## Unreleased

- Add `pragmatic-inference-trainer`: interactive Chinese pragmatic inference training with evidence calibration, scenario bank, and four-week progression.
- Add `artifact-driven-research`: persistent research artifacts, evidence and decision traceability, revision-aware handoffs, and behavioral evaluation cases.

- Add `interactive-technical-explainer`: verifiable interactive technical explanations with optional 3D and a representative browser fixture.
- Align audit verdicts with claim-specific evidence; preserve manual invocation, consolidate semantic references, and extract the review-pack template.
- Breaking naming change: restore descriptive names for nine former personal-prefix skills. Update paths, indexes and invocation examples; see [MIGRATION.md](MIGRATION.md). Skill behavior and attribution are unchanged.
- Evaluate project boundaries with claim-specific evidence and scope semantic reports to supported rules. Calibration cases are maintained under `evals/`.
- Load the simplify test portfolio on demand and accept equivalent version-specific sources where repository policy permits them.

## 0.4.0

- Remove `scripts/`.
- Remove `registry.yaml`.
- Keep the repo minimal and human-readable.
- Keep only:
  - root README
  - skills
  - skill README files
  - templates
  - changelog

## 0.3.0

- Move usage prompts into each skill's own `README.md`.
- Add `SKILL_README_TEMPLATE.md`.

## 0.2.0

- Add `skills/README.md`.
- Keep all skills flat under `skills/<skill-name>/SKILL.md`.

## 0.1.0

- Add `project-boundary-auditor` skill.
- Add `bug-or-boundary` lightweight classifier.
