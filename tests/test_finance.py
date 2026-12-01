import copy
import importlib.util
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('finance',ROOT/'tools/finance.py')
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
class FinanceChecks(unittest.TestCase):
    def setUp(self):
        self.tx=f.load_csv(ROOT/'knowledge/GT_Finance_Spend_Transactions.csv')
        self.budget=f.load_csv(ROOT/'knowledge/GT_Finance_Denver_Budget.csv')
    def test_recovered_rows_match_prior_totals(self):
        s=f.snapshot(self.tx,self.budget)
        self.assertEqual((s['transaction_count'],s['budget_line_count']),(55,20))
        self.assertEqual((s['budget_cents'],s['paid_cents'],s['pending_cents']),
                         (45000000,10656932,2824947))
        self.assertEqual(s['recorded_total_cents'],13481879)
    def test_scenario_preserves_total_and_priority_union(self):
        s=f.snapshot(self.tx,self.budget)
        self.assertEqual(s['original_signage_cents'],335154)
        self.assertEqual(s['conditional_signage_cents'],2031233)
        self.assertEqual(s['conditional_signage_excess_cents'],631233)
        self.assertEqual(len(s['above_5000_ids']),6)
        self.assertEqual(len(s['priority_ids']),9)
        self.assertIsNone(s['available_to_authorize'])
        self.assertIsNone(s['forecast_to_complete'])
    def test_exact_threshold_is_not_above_5000(self):
        self.tx[0]['Amount_USD']='5000.00'
        self.assertNotIn(self.tx[0]['Txn_ID'],f.snapshot(self.tx,self.budget)['above_5000_ids'])
        self.tx[0]['Amount_USD']='5000.01'
        self.assertIn(self.tx[0]['Txn_ID'],f.snapshot(self.tx,self.budget)['above_5000_ids'])
    def test_duplicate_is_rejected_without_deletion(self):
        self.tx.append(copy.deepcopy(self.tx[0]))
        with self.assertRaisesRegex(ValueError,'Duplicate'):f.snapshot(self.tx,self.budget)
        self.assertEqual(len(self.tx),56)
    def test_blank_and_bad_status_are_rejected(self):
        self.tx[0]['Amount_USD']=''
        self.tx[1]['Payment_Status']='Approved'
        errs=f.validate(self.tx,self.budget)
        self.assertTrue(any('invalid amount' in x for x in errs))
        self.assertTrue(any('unknown payment status' in x for x in errs))
    def test_nonfinite_and_subcent_rejected(self):
        for bad in ['NaN','Infinity','1.005']:
            with self.assertRaises(ValueError):f.cents(bad)
    def test_category_mismatch_is_flagged(self):
        self.tx[0]['Category']='Marketing'
        self.assertTrue(any('inconsistent category' in x for x in f.validate(self.tx,self.budget)))
    def test_stale_snapshot_or_missing_case_record_is_rejected(self):
        self.tx[0]['Txn_Date']='2026-12-01'
        self.assertTrue(any('after case date' in x for x in f.validate(self.tx,self.budget)))
        self.tx=[r for r in self.tx if r['Txn_ID']!='TXN-9101']
        with self.assertRaises(ValueError):f.snapshot(self.tx,self.budget)
    def test_does_not_mutate_inputs(self):
        old=copy.deepcopy(self.tx);oldb=copy.deepcopy(self.budget)
        f.snapshot(self.tx,self.budget)
        self.assertEqual(self.tx,old);self.assertEqual(self.budget,oldb)
if __name__=='__main__':unittest.main()
