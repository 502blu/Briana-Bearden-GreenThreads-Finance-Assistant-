# Source availability and provenance

Prepared December 1 2026 for Briana Bearden. The fictional business case remains set on July 14 2026.

## What is available

| File | Provenance and role | Limit |
|---|---|---|
| knowledge/GT_Finance_Spend_Transactions.csv | Recovered transcription of the complete 55-row CSV text read earlier in this conversation | Original uploaded bytes could not be retrieved in this run; not an original-file hash match |
| knowledge/GT_Finance_Denver_Budget.csv | Recovered transcription of all 20 allocation rows read earlier | Same limitation; totals checked to $450,000 |
| knowledge/Finance_Source_Packet_Extract.md | Transcription/paraphrase of invoice examples, FIN-02 and memo from the earlier source read | Original Sources_Finance.pdf was not available; not a substitute for full invoice images |
| knowledge/Case_Brief_Extract.txt | Retained pdftotext extract from the earlier case PDF | Text only; exact original PDF not included |
| knowledge/Denver_Lease_Extract.txt | Retained pdftotext extract from the earlier lease PDF | Text only; lease summary, not confirmation of execution |
| knowledge/HW2_Finance_Synthesis.pdf | Retained rendered version of the spaced HW2 synthesis | Prior analysis, not primary evidence; any conflicting primary source controls |
| knowledge/HW3_Executive_Recommendation.pdf | Retained rendered one-page HW3 recommendation | Prior analysis with a conditional signage scenario |
| knowledge/Verified_Finance_Checkpoints.json | Newly calculated from these recovered CSVs by tools/finance.py | Derived checks, not independent primary evidence |

The earlier source files were absent from the current attachment set, and Library lookup/materialization did not recover them. No missing original is silently described as uploaded, current or independently audited. Restoring the original CSVs and source PDFs is preferable before relying on this beyond the classroom pilot. Preserve the recovery note in version history even after replacement.

## Recovery checks actually performed

- 55 unique transaction IDs and 55 unique invoice references; 20 unique budget lines.
- June 2 through July 12 2026 transaction dates; no dates beyond the July 14 case snapshot.
- Required fields present, valid Paid/Pending labels, whole-cent amounts and all budget joins valid.
- Category and owner labels agree with each recorded budget key. This does not prove coding is economically correct.
- Total plan $450,000; Paid $106,569.32; Pending $28,249.47; recorded total $134,818.79. These agree with the earlier analysis totals.
- Conditional signage $20,312.33; plan $14,000; excess $6,312.33; nine unique priority records. These agree with the earlier scenario.
- Nine executable regression tests passed, including rejecting malformed inputs. See tests/calculation-test-output.txt.

Matching totals and uniqueness checks cannot certify that every cell equals the missing originals. No approval record, full purchase-order register, forecast to complete or actual opening-day revenue is present. Do not invent any of these.

## When original files are restored

Compare every CSV cell by transaction ID or budget-line key before replacing the recovery copies. Keep source filenames and source date. Record any changed cells and rerun validation and tests. Add original PDFs alongside the extracts and tell the assistant which version controls. Replace hard-coded checkpoint expectations only after reviewing actual source changes; do not edit tests just to make a failed check pass.

## Public and production boundaries

This package is coursework based on the supplied fictional case. Do not add real invoices, bank details, applicant data, credentials or private employee records to the public repository. Authorization to publish this class package does not authorize publishing future production data. Check class distribution requirements before adding any additional course materials.
