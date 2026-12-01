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

## Manual invocation in Claude Code

For standalone project or personal installations of `project-boundary-auditor` and `semantic-extraction`, merge the two entries from [the Claude Code settings](.claude/settings.json) into the receiving project's `.claude/settings.json` or the user's `~/.claude/settings.json` **before copying or upgrading the skill directories**. Preserve all existing settings. Copying only the directories makes them available for automatic selection. In `/skills`, verify both show `user-only`, then call `/project-boundary-auditor` or `/semantic-extraction`.

For Claude Code versions without `skillOverrides`, or a Claude plugin distribution, keep `disable-model-invocation: true` in the installed Claude-specific copy of each skill. Other Agent Skills clients can consume the portable directories and control invocation with their own settings.
