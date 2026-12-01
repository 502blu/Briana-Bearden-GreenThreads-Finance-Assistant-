"""Read-only checks for the GreenThreads coursework extract; standard library only."""
import csv
import json
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOVES = {'TXN-9101': 'Signage', 'TXN-9116': 'Signage',
         'TXN-9104': 'General contractor', 'TXN-9105': 'Furniture'}

def cents(value):
    try:
        amount = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError('Invalid currency amount') from exc
    if not amount.is_finite() or amount * 100 != (amount * 100).to_integral_value():
        raise ValueError('Currency requires finite values and whole cents')
    return int(amount * 100)

def load_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def validate(tx, budget):
    errors = []
    if not tx or not budget:
        return ['Both datasets must contain records']
    required_tx = {'Txn_ID','Txn_Date','Budget_Line','Category','Owner_Function',
                   'Vendor','Amount_USD','Payment_Status','Invoice_Ref'}
    required_budget = {'Budget_Line','Category','Owner_Function','Budgeted_USD'}
    if any(not required_tx.issubset(r) for r in tx) or any(not required_budget.issubset(r) for r in budget):
        return ['Required columns missing']
    for label, records, key in [('transaction IDs',tx,'Txn_ID'),('invoice refs',tx,'Invoice_Ref'),
                                ('budget keys',budget,'Budget_Line')]:
        if any(n > 1 for n in Counter(r[key] for r in records).values()):
            errors.append('Duplicate ' + label + '; investigate rather than silently delete')
    lookup = {r['Budget_Line']:r for r in budget}
    for i,r in enumerate(budget,2):
        if any(r.get(k) is None or not str(r[k]).strip() for k in required_budget):
            errors.append(f'Budget row {i}: missing field')
        try:
            if cents(r['Budgeted_USD']) < 0: raise ValueError('negative allocation')
        except (ValueError, TypeError): errors.append(f'Budget row {i}: invalid amount')
    for i,r in enumerate(tx,2):
        if any(r.get(k) is None or not str(r[k]).strip() for k in required_tx):
            errors.append(f'Transaction row {i}: missing field')
        try:
            if cents(r['Amount_USD']) <= 0: raise ValueError('nonpositive amount')
        except (ValueError, TypeError): errors.append(f'Transaction row {i}: invalid amount')
        try:
            if date.fromisoformat(r['Txn_Date']) > date(2026,7,14):
                errors.append(f'Transaction row {i}: after case date; confirm snapshot')
        except (ValueError, TypeError): errors.append(f'Transaction row {i}: invalid date')
        if r['Payment_Status'] not in {'Paid','Pending'}:
            errors.append(f'Transaction row {i}: unknown payment status')
        if r['Budget_Line'] not in lookup:
            errors.append(f'Transaction row {i}: unknown budget line')
        else:
            b = lookup[r['Budget_Line']]
            if (r['Category'],r['Owner_Function']) != (b['Category'],b['Owner_Function']):
                errors.append(f'Transaction row {i}: inconsistent category or function')
    return errors

def snapshot(tx=None, budget=None):
    if tx is None: tx = load_csv(ROOT/'knowledge/GT_Finance_Spend_Transactions.csv')
    if budget is None: budget = load_csv(ROOT/'knowledge/GT_Finance_Denver_Budget.csv')
    errors = validate(tx,budget)
    if errors: raise ValueError('; '.join(errors))
    status = defaultdict(int);lines = defaultdict(int)
    for r in tx:
        value = cents(r['Amount_USD']);status[r['Payment_Status']] += value;lines[r['Budget_Line']] += value
    allocations = {r['Budget_Line']:cents(r['Budgeted_USD']) for r in budget}
    scenario_lines = lines.copy()
    for r in tx:
        if r['Txn_ID'] in MOVES:
            value = cents(r['Amount_USD'])
            scenario_lines[r['Budget_Line']] -= value
            scenario_lines[MOVES[r['Txn_ID']]] += value
    if set(MOVES)-{r['Txn_ID'] for r in tx}:
        raise ValueError('Scenario requires all four cited transactions')
    if sum(lines.values()) != sum(scenario_lines.values()):
        raise ValueError('Reclassification changed project total')
    above = [r for r in tx if cents(r['Amount_USD']) > 500000]
    priority = sorted({r['Txn_ID'] for r in above} | set(MOVES))
    total = sum(status.values());limit = sum(allocations.values())
    return {
        'case_date':'2026-07-14', 'source_status':'Recovered CSV transcription; see SOURCE_STATUS.md',
        'transaction_count':len(tx), 'budget_line_count':len(budget),
        'first_transaction_date':min(r['Txn_Date'] for r in tx),
        'last_transaction_date':max(r['Txn_Date'] for r in tx),
        'budget_cents':limit, 'paid_cents':status['Paid'], 'pending_cents':status['Pending'],
        'recorded_total_cents':total, 'budget_less_extract_cents':limit-total,
        'forecast_to_complete':None, 'available_to_authorize':None,
        'above_5000_ids':sorted(r['Txn_ID'] for r in above),
        'above_5000_total_cents':sum(cents(r['Amount_USD']) for r in above),
        'original_signage_cents':lines['Signage'], 'signage_budget_cents':allocations['Signage'],
        'conditional_signage_cents':scenario_lines['Signage'],
        'conditional_signage_excess_cents':scenario_lines['Signage']-allocations['Signage'],
        'conditional_signage_ids':MOVES, 'priority_ids':priority,
        'meta_invoice_supported_correction':{'id':'TXN-9129','invoice':'INV-23072',
            'amount_cents':171201,'from':'Launch event','to':'Paid social','posting_approved':None},
        'lines':[{**b,'recorded_cents':lines[b['Budget_Line']],
            'budget_less_recorded_cents':allocations[b['Budget_Line']]-lines[b['Budget_Line']]}
            for b in budget],
        'limitations':['Pending is not proof of approval or commitment',
                      'Open purchase orders and cost to complete not supplied',
                      'Four signage scenario moves require invoice descriptions',
                      'Matching totals do not establish byte identity with missing originals']}

if __name__ == '__main__':
    print(json.dumps(snapshot(),indent=2))
