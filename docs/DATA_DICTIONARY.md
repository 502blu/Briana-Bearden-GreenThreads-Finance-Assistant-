# Field meanings and limits

One transaction row is one recorded invoice transaction, not necessarily a purchase order, payment event or legally committed obligation.

| Field | Interpretation used | Limit |
|---|---|---|
| Txn_ID | Transaction identifier; unique in recovered copy | Does not prove complete ledger coverage |
| Txn_Date | Recorded transaction date; ISO format | Not assumed approval or cash-payment date |
| Budget_Line | Recorded allocation key | A valid key can still be a wrong service code |
| Category | Broad budget grouping | Checked to budget join; not to invoice purpose |
| Owner_Function | Recorded responsible function | Does not prove who approved |
| Vendor | Recorded payee | Name alone cannot establish services or SKU identity |
| Amount_USD | Recorded amount in USD | Tax treatment and full invoice scope not provided |
| Payment_Status | Paid or Pending | Pending does not establish approval, commitment or timing |
| Invoice_Ref | Invoice identifier | Three excerpt examples available; remaining full invoices missing |
| Budgeted_USD | Planned USD allocation by line | No forecast-to-complete or documented allocation-change history |

Budget_Line, Category and Owner_Function have the same role in both files. Derived totals use integer cents. SOURCE_STATUS.md explains why the CSVs are recovered transcriptions.
