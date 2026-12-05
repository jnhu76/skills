# Skill Name Migration

Descriptive names are canonical again. The nine short personal keys are retired; the original descriptive names are restored without changing behavior.

| Retired key | Current name |
|---|---|
| `jn-audit` | `project-boundary-auditor` |
| `jn-bug` | `bug-or-boundary` |
| `jn-company` | `company-generation-screener` |
| `jn-sandbox` | `sandbox-gap-finder` |
| `jn-semantic` | `semantic-extraction` |
| `jn-vocab` | `english-vocab-card-builder` |
| `jn-sentence` | `english-sentence-pattern-miner` |
| `jn-chunk` | `english-listening-chunk-trainer` |
| `jn-feedback` | `english-output-feedback-coach` |

## Upgrade existing installations

Replace each old directory with its new directory in the relevant project/user agent skill root, preserving local edits. Update slash commands, prompts, configuration references, installation paths and bookmarks. Reload skill discovery and verify each new name appears once. Do not keep duplicate aliases. External repositories and local installations are not changed automatically.

Use lowercase kebab-case capability names; align directory and frontmatter name. Keep author attribution in metadata. Renaming breaks invocation/path compatibility, not behavior.

## Invocation compatibility

`project-boundary-auditor` and `semantic-extraction` retain `disable-model-invocation: true` as a Claude Code extension, preserving their pre-existing manual-only invocation policy in clients that honor it. It is not part of the core Agent Skills specification; strict skills-ref validation of the original packages may reject it. Do not remove it merely to pass validation. Other clients may ignore the extension: verify their invocation settings before installing if automatic selection is unwanted. Descriptions are routing guidance, not a runtime guarantee. No repository settings merge is required for this revision.
