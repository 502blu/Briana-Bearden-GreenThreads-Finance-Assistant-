# Add this rule to the existing Project instructions

Testing found an evidence gap: the supplied excerpts match independently checked numbers but do not show whether the Project itself executed calculations. This is not a proved arithmetic error or a fabricated hallucination. The repository instructions now include the following rule. The user still needs to add it to the live Project and run the retest below.

```text
For every numeric review, include a brief calculation-evidence note stating whether you actually executed code in this response, which source files and filters you used, and the relevant row counts. If you did not recalculate a figure, label it as reported from existing material rather than newly calculated. A match to a number in project instructions, a checkpoint file or an earlier report is not independent verification. Provide the executed code or reproducible formulas when asked.
```

## Retest after adding the rule

```text
Recalculate Paid and Pending totals from the uploaded transaction CSV. Include the actual code or formulas used, row counts, and a calculation-evidence note stating whether you executed code in this response. If execution is unavailable, say so instead of claiming a fresh calculation.
```

No post-change Project retest has been supplied yet. Retain the actual output after running it; do not substitute expected numbers for a test result.
