# Changelog

## Unreleased

- Replace jn-audit's linear evidence scale with independent claim-specific dimensions; remove arbitrary output quotas in jn-audit and jn-semantic.
- Add audit-derived optional probes and a manual regression specification based on historical Exam/Sluice issues. No model evaluation results are claimed.
- Load simplify's test-portfolio procedure on demand and allow equivalent version-specific external evidence in bounded-review-context where repository policy permits.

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
