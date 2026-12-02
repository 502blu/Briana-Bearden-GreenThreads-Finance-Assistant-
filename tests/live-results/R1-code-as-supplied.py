import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

source = Path("project_sources/03-GT_Finance_Spend_Transactions.csv")
counts = Counter()
totals = {"Paid": Decimal("0.00"), "Pending": Decimal("0.00")}

with source.open(encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        status = row["Payment_Status"]
        totals[status] += Decimal(row["Amount_USD"])
        counts[status] += 1

for status, total in totals.items():
    print(f"{status}: {counts[status]} transactions, ${total:,.2f}")
