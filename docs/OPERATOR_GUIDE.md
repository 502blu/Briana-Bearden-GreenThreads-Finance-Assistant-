# Run the assistant with an existing employee

**Owner:** Existing Finance reviewer. **Escalation:** PM to Jennifer CFO. **Routine request:** “Run the weekly finance review.” No new corporate role is assumed.

## Weekly routine

1. Upload the latest approved budget extract and dated invoice transaction extract. Specify that they replace the previous snapshot. Add relevant new invoice descriptions without private payment information.
2. Ask: “Run the weekly finance review. Separate Paid and Pending, validate the data, and give me an exception queue with source IDs, proposed coding, evidence level, approval owner and missing evidence.”
3. Read the decision and exception queue first. Verify original invoice service details for proposed recoding and inspect approval records for threshold exceptions.
4. The PM routes invoices above $5,000, proposed line overruns and any contingency draw to Jennifer. Jennifer decides. The reviewer records the decision and, through the normal accounting system, posts an approved correction.
5. Retain the original, proposed and approved values with the approver, date and supporting invoice. A model response is not an approval record.

If a file is missing or validation fails, fix the source or obtain clarification before using its totals. The assistant should give a bounded partial result instead of guessing. Finance should not have to code, debug Python or repeat all calculations by hand to operate the routine; the supplied Python script is optional audit support.

## Pilot success criteria proposed for measurement

For the next reviewed batch, log review minutes, exception count, reviewer-accepted corrections and any unsupported statements. Establish the manual baseline first. Require exact arithmetic reconciliation and no silently invented actuals. Do not claim a measured time saving or correction accuracy before collecting results.

## First review using this package

These are recovered coursework files. Verify SOURCE_STATUS.md and restore original PDFs/CSVs if available. The default case date is July 14 2026; an employee uploading a later snapshot must provide its date. Do not let the current calendar date make historical plans appear to be actual results.
