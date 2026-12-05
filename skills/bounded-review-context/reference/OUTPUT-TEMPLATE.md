## Output Format

```markdown
# Review Context Pack: <branch / PR / Job>

## 0. Agent Directives

> Read before any review action.

### Pre-flight

- This Review Context Pack is the boundary and entry context.
- Use only the files, diffs, and evidence allowed by this pack.
- Do not use chat history or unrelated repository context.
- Read Scope Lock (section 2) before reviewing any file.
- Start with files listed in Changed Surface (section 5) and Impact Map (section 6).
- To inspect any additional file, first document a valid Expansion Trigger.
- Additional file inspection is allowed only when it remains inside the current PR impact chain.

### Hard limits

- Do not inspect additional files without a documented valid Expansion Trigger.
- Do not inspect files outside the current PR impact chain.
- Do not read other phase directories.
- Do not read full git history.
- Do not read old review profiles.
- Do not read chat history.
- Do not perform final review beyond the Scope Lock.

### Allowed context

- Files in Changed Surface table (section 5).
- Files in Impact Map (section 6) that are inside Scope Lock.
- External evidence listed in section 4.

### External evidence actions

Before relying on a material external claim, verify each required topic in External Evidence Gate (section 4) using the repository-required provider or equivalent version-specific primary evidence. If the claim remains unsupported and material, mark the gap as blocking in Required Reviewer Output (section 11).

### Expansion rule

If you need to review a file NOT in the lists above:

1. State the trigger (import/call from changed file).
2. Verify trigger is valid per Expansion Trigger Rule (section 3).
3. Document in Scope Lock Compliance Check (section 14).

### Violation protocol

If any boundary is violated:

1. STOP immediately.
2. Log in Scope Lock Compliance Check (section 14).
3. Mark Compliance Verdict as NO.

## 1. PR Intent

- Goal:
- Original problem:
- Expected behavior:
- Non-goals:

## 2. Scope Lock

- Primary target:
- Secondary checks:
- In scope:
- Out of scope:
- Allowed / likely files:
- Conditional files:
- Forbidden context expansion:
- Output path sanity check:

## 3. Context Budget Used

### Used

-

### Intentionally Not Inspected

-

### Expansion Triggers

-

## 4. External Evidence Gate

- External evidence required: YES / NO / UNCLEAR
- Reason:

| Topic | Needs external evidence? | Evidence present? | Gap | Reviewer action |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## 5. Changed Surface

| File | Changed behavior | Why it matters | Review focus |
| --- | --- | --- | --- |
|  |  |  |  |

## 6. Impact Map

### Upstream Callers

| Caller | How it reaches this change | Risk |
| --- | --- | --- |
|  |  |  |

### Downstream Consumers

| Consumer | What it receives / depends on | Risk |
| --- | --- | --- |
|  |  |  |

### Minimal Call Chain / Data Flow

```text
...
```

## 7. Contract / Invariant Checklist

-

## 8. Pollution Risk Checklist

-

## 9. Boundary Drift Suspicion

-

## 10. Regression Proof Required

| Risk | Required test / evidence | Required assertion |
| --- | --- | --- |
|  |  |  |

## 11. Required Reviewer Output

| File / location | Issue | Severity | Introduced by current PR? | Blocking? | Suggested handling |
| --- | --- | --- | --- | --- | --- |

## 12. Missing Information

-

## 13. Handoff

Use `superpowers/requesting-code-review` with this Review Context Pack.

Do not use the full conversation history as review context.
Review along the current diff impact chain only.
Do not search unrelated phase documents.
Do not force unrelated historical debt into this PR.
Do not perform final code review inside this pack generation step.

## 14. Scope Lock Compliance Check

This section is mandatory. The downstream reviewer uses it to verify boundary integrity.

### Files Read

| File | Inside Scope Lock? | Reason |
| --- | --- | --- |
|  |  |  |

### Expansion Triggers Used

| Trigger | Evidence | Still inside PR impact chain? |
| --- | --- | --- |
|  |  |  |

### Forbidden Context Accessed

- NONE / list each violation

### Compliance Verdict

- All context within Scope Lock: YES / NO
- Violations found: NONE / list
- Impact on review integrity: NONE / list
```
