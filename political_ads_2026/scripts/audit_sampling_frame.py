#!/usr/bin/env python3
"""Check issue-based research infrastructure; does not retrieve online advertisements."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(p):
    with (root/p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
leads=read('data/ad_leads.csv')
plan=read('data/issue_search_plan.csv')
required={'fraud','immigration','public_safety'}
covered={r['query_family'] for r in plan if r['include_somali_keyword']=='no'}
assert required.issubset(covered),f'Missing core issue searches: {required-covered}'
assert len({r['query_id'] for r in plan})==len(plan),'Duplicate query ids'
assert len({r['record_id'] for r in leads})==len(leads),'Duplicate record ids'
assert all(r['execution_status'] in ('not_executed','in_progress','completed','blocked') for r in plan)
print(f'Candidate leads: {len(leads)} (not verified as an exhaustive universe)')
print(f'Planned search queries: {len(plan)}')
print('Executed complete search queries:',sum(r['execution_status']=='completed' for r in plan))
print('Validated original creative files:',sum(r['verified_original_creative']=='yes' for r in leads))
print('PASS: issue-first search design is specified; actual collection and screening remain outstanding.')
