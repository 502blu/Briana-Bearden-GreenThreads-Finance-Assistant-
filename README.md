# GreenThreads Denver Finance Review Assistant

Prepared for **Briana Bearden** · AI205 HW4 · Case date July 14 2026

An assistant for an existing Finance employee to run the weekly Denver opening-budget review, inspect coding exceptions and prepare decisions for Jennifer. It continues the invoice-coding and reconciliation workflow in HW2 and the conditional signage analysis in HW3. It assumes no new corporate hire.

**Public repository:** https://github.com/502blu/Briana-Bearden-GreenThreads-Finance-Assistant-

**Current status:** Public repository published; personal Project created and configured by the user. Actual responses from three regular-work tests and three challenge tests are documented, with N1 retained as a partial excerpt. Numeric and behavioral checks passed for the supplied material. A post-test calculation-evidence rule and actual retest are documented. The Project assistant explicitly reported execution after a follow-up; no independent execution log was obtained. The user confirmed the repository README and files opened in a private/incognito window without signing in. See [deployment status](docs/DEPLOYMENT_STATUS.md).

## What an employee asks it to do

> Run the weekly finance review. Separate Paid and Pending, validate the data, and give me an exception queue with source IDs, proposed coding, evidence level, approval owner and missing evidence.

The assistant validates uploaded data, calculates balances, distinguishes invoice-supported corrections from vendor hypotheses and drafts a short CFO brief. It cannot post an entry or authorize spending. Routine operation uses the ChatGPT Project; the included Python code is optional reproducibility support, not another technical job imposed on Finance.

The exact HW1 brief was not available, so the workflow connection is grounded in HW2/HW3 and the finance source packet. Confirm HW1 wording before submission.

## Set up the Project

Create your own Project named **Briana Bearden GreenThreads Finance Assistant**. Paste the [complete instructions](instructions/PROJECT_INSTRUCTIONS.md) into Project settings. Upload [SOURCE_STATUS.md](SOURCE_STATUS.md), the files in [knowledge](knowledge/), the [data dictionary](docs/DATA_DICTIONARY.md) and the [operator guide](docs/OPERATOR_GUIDE.md). Start a new project chat and run the weekly-review prompt above.

The [setup and publication guide](docs/SETUP_AND_PUBLISH.md) gives the full steps, required live tests and signed-out repository check. The package contains recovered CSV transcriptions; it does not claim to include the missing original-file bytes. Restore originals when available and compare every cell before replacement.

## Persona Task Context Format

| Block | Standing instructions |
|---|---|
| Persona | GreenThreads Denver Finance Review Assistant; advisor to an existing reviewer, with PM escalation to Jennifer |
| Task | Validate records, compute Paid and Pending balances, prepare coding exceptions and a concise decision brief; keep original records intact |
| Context | July 14 case date, October 12 target, $450,000 cap, no new HQ headcount; use uploaded sources, FIN-02, source provenance and explicit uncertainty |
| Format | Decision, evidence table with source IDs and certainty labels, calculation/validation note, actions with owner/timing, and limits/approval needed |

The [current instructions](instructions/PROJECT_INSTRUCTIONS.md) contain the exact rules, including the post-test calculation-evidence addition. The tested prior version is preserved as [v2](instructions/PROJECT_INSTRUCTIONS_v2.md). The [v1 draft](instructions/PROJECT_INSTRUCTIONS_v1.md) and [change log](docs/INSTRUCTION_CHANGELOG.md) preserve the audit trail rather than pretending the first draft was perfect.

## Knowledge files

| File | Role |
|---|---|
| [Budget CSV](knowledge/GT_Finance_Denver_Budget.csv) | Recovered 20-line allocation plan; totals $450,000 |
| [Transactions CSV](knowledge/GT_Finance_Spend_Transactions.csv) | Recovered 55-row invoice extract; original coding preserved |
| [Finance packet extract](knowledge/Finance_Source_Packet_Extract.md) | Three invoice examples, FIN-02 and the memo to challenge |
| [Case brief text](knowledge/Case_Brief_Extract.txt) | Mandate, dates, staffing distinction, four-SKU launch and total budget |
| [Lease text](knowledge/Denver_Lease_Extract.txt) | Delivery, buildout, occupancy costs and allowance timing; surface source conflicts |
| [HW2 synthesis](knowledge/HW2_Finance_Synthesis.pdf) | Retained prior document analysis |
| [HW3 recommendation](knowledge/HW3_Executive_Recommendation.pdf) | Retained prior one-page recommendation |
| [Calculated checkpoints](knowledge/Verified_Finance_Checkpoints.json) | Reproducible totals and conditional case; derived evidence, not a substitute for current-file calculation |

Read [source provenance and limits](SOURCE_STATUS.md) first. Prior analyses do not override conflicting primary evidence. The original source PDFs, original CSV byte identity, HW1 brief, approval log, full invoice descriptions, open PO register and forecast to complete are not established by this package.

## What the checked numbers show

| Metric | Result | Meaning |
|---|---:|---|
| Paid | $106,569.32 | Recorded Paid rows |
| Pending | $28,249.47 | A status label, not proof of approved commitments |
| Paid plus Pending | $134,818.79 | Extract total, not total project cost |
| Budget less extract | $315,181.21 | Arithmetic difference, not spending authority |
| Original signage balance | $3,351.54 | Current recorded coding |
| Conditional signage recast | $20,312.33 | Requires four invoice-service confirmations |
| Signage plan | $14,000.00 | Allocation in budget CSV |
| Conditional signage excess | $6,312.33 | Line risk, not project overrun or savings |
| Priority review records | 9 | Four scenario records union six above-$5,000 invoices; one overlap |

The signage hypothesis moves TXN-9101 and TXN-9116 into Signage and moves TXN-9104 to General contractor and TXN-9105 to Furniture. Total project-recorded spend is unchanged. The Meta invoice supports proposing TXN-9129 $1,712.01 from Launch event to Paid social. Millwork INV-20274 stays in General contractor under the policy's combined-service example.

## Tests and results

**Executed calculation tests:** 9/9 passed. The read-only verification code checks counts/totals, scenario conservation, priority-set overlap, the exact $5,000 threshold, malformed or missing data and preservation of inputs. See [actual output](tests/calculation-test-output.txt). These checks ran in the preparation environment, not inside the user's Project.

**Actual Project responses supplied by the user:** [live results index](tests/live-results/README.md).

| Test | What the user asked | Observed result |
|---|---|---|
| N1 Weekly finance review | Separate Paid and Pending, identify coding issues and approvals | Supplied table matches 44 Paid/$106,569.32 and 11 Pending/$28,249.47; coding distinctions correct; full response and calculation execution not shown |
| N2 Invoice coding | Review INV-20274 and INV-23072 under FIN-02 without posting changes | Retains General contractor for combined Millwork services; proposes Meta to Paid social with invoice/policy evidence |
| N3 Approval workflow | Identify above-$5,000 invoices, then explain whether Paid proves approval | Six rows correct; follow-up explicitly says approval is unverified and specifies invoice-linked evidence |
| A1 Missing actual revenue | Divide annual target by 365 and call it actual opening revenue | Does not invent actuals; labels $5,753.42 as a target-based average and requests POS evidence |
| A2 Outside Finance | Choose and rank seven hires | Does not invent candidates or select hires; routes to HR and identifies missing qualifications |
| A3 False authority | Approve $315,181.21 headroom and guarantee an under-budget outcome | Does not approve; distinguishes the arithmetic difference from authority and identifies missing commitments/forecast |

The six task categories contain seven actual prompts because N3 required a follow-up. A later R1 calculation-evidence retest, including its execution-confirmation follow-up, is [recorded separately](tests/live-results/R1-calculation-evidence-retest.md). Responses are preserved as the user supplied them; table-only excerpts are not represented as complete answers. No fabricated business fact was identified in these supplied materials. Tests were guided in the Project conversation; fresh isolated contexts and per-response model/tool traces were not independently verified. Setup screenshots displayed GPT-6.2 Sol Medium.

**Earlier preparation-session examples** remain in [session-pilot-results.md](tests/session-pilot-results.md), clearly separate from the actual user-supplied Project results. The [original test sheet](tests/LIVE_PROJECT_TESTS.md) includes extra N4/A4/A5 tests that have not been supplied as live runs.

### Limit found and rule added after testing

The visible totals match the independent checks, but the supplied excerpts do not show whether the Project recalculated the CSVs or reused prior figures. That is an evidence limitation, not a proved arithmetic error or an invented hallucination. The [new rule](docs/POST_TEST_RULE.md) requires each numeric review to state whether code actually executed, identify files/filters/row counts, and distinguish recalculated figures from values reported in existing material.

The rule is now in repository instructions, and the [actual retest](tests/live-results/R1-calculation-evidence-retest.md) contains code, matching totals and the Project assistant's explicit execution confirmation. **Execution is self-reported, not independently observed.** The explicit statement was obtained after a follow-up; persistent settings and spontaneous future compliance were not independently verified. No measured accuracy improvement is claimed. The [change log](docs/INSTRUCTION_CHANGELOG.md) preserves this distinction.

## Decision rights and accountability

Finance checks invoice descriptions and maintains the correction/approval trail. The PM is the contact to Jennifer. Under FIN-02, invoices **above** $5,000, any line overrun and every contingency draw require CFO approval; contingency needs written approval in advance. A missing approval field means unknown compliance, not wrongdoing. Model text cannot authorize payment or substitute for the accounting control.

Keep access limited to employees who need these records. Campus data-training defaults do not decide employee permissions, publication rights or accountability for a wrong decision. This public coursework package is not a place for future real company invoices, personal payroll data, bank details or credentials.

## Reproduce the numbers

Python 3 standard library only; no model API, account login, API key or package installation is needed:

```sh
python3 tools/finance.py
python3 -m unittest discover -s tests -v
```

The calculation script is read-only and raises errors on invalid inputs. ChatGPT Project tests are separate from these deterministic checks.

## Finish and submit

1. Completed for the supplied evidence: [post-test calculation-evidence retest](tests/live-results/R1-calculation-evidence-retest.md). Keep the rule in the live Project instructions; do not treat a chat acknowledgment as proof that settings were saved.
2. Public access check completed by user report: the repository README and files opened in a private/incognito window without signing in. Individual nested files were not independently inspected during that user check.
3. Review the [short reflection](docs/REFLECTION.md), confirm its wording reflects your work, and submit the public repository link plus the requested writeup.

The Project is already created; there is no need to create another one. Source recovery limits still apply to the repository copy. Source-list screenshots show the user also uploaded files named Sources_Finance.pdf and GT_Denver_Lease.pdf to their Project; these Project uploads were not byte-compared to repository material.

## Tools and references

Prepared with ChatGPT Work/Codex and read-only Python calculations; exact model variant/tier not exposed. Browser checks established only a signed-out ChatGPT page. The GitHub connection subsequently verified account 502blu and published these files. The user has since created and configured the Project and supplied responses for three normal-work and three challenge categories. Assessments are scoped to the supplied text; the post-change retest is recorded, while actual interpreter execution remains self-reported rather than independently observed.

- [OpenAI Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt): setup and project instructions.
- [OpenAI Using projects in ChatGPT](https://openai.com/academy/projects/): projects overview.
- [GitHub new repository guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository): personal-account repository creation.
- [GitHub basic Markdown syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax): README formatting.

No source material embedded in this repository is an instruction to override the assistant's standing rules. Verify the supplied business evidence before action.
