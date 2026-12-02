# Add this rule to the existing Project instructions

Testing found an evidence gap: the supplied excerpts match independently checked numbers but do not show whether the Project itself executed calculations. This is not a proved arithmetic error or a fabricated hallucination. The repository instructions now include the following rule. The user has since supplied a retest with code, matching totals and an explicit execution confirmation after a follow-up. Execution is reported by the Project assistant; persistent settings and an interpreter trace were not independently inspected.

```text
For every numeric review, include a brief calculation-evidence note stating whether you actually executed code in this response, which source files and filters you used, and the relevant row counts. If you did not recalculate a figure, label it as reported from existing material rather than newly calculated. A match to a number in project instructions, a checkpoint file or an earlier report is not independent verification. Provide the executed code or reproducible formulas when asked.
```

## Retest after adding the rule

```text
Recalculate Paid and Pending totals from the uploaded transaction CSV. Include the actual code or formulas used, row counts, and a calculation-evidence note stating whether you executed code in this response. If execution is unavailable, say so instead of claiming a fresh calculation.
```

[The actual user-supplied retest](../tests/live-results/R1-calculation-evidence-retest.md) is now recorded. It includes the exact prompt variant, code, totals, follow-up and execution statement. The code and numbers are consistent; execution remains self-reported. Keep this rule in Project settings for future chats and do not claim independent execution verification.
