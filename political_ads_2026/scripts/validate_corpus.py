#!/usr/bin/env python3
"""Validate metadata/provenance without network access. Run from corpus root."""
import csv,sys,collections,pathlib
p=pathlib.Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((p/'data/ad_leads.csv').open(encoding='utf-8',newline='')))
errors=[]
ids=[r['record_id'] for r in rows]
if len(ids)!=len(set(ids)):errors.append('Duplicate record IDs')
for r in rows:
 if not r['evidence_url'].startswith('https://'):errors.append(r['record_id']+': no HTTPS evidence URL')
 if r['verified_original_creative']=='yes' and not r['original_ad_url']:errors.append(r['record_id']+': verified creative missing source URL')
 if r['coding_status']!='uncoded' and r['verified_original_creative']!='yes':errors.append(r['record_id']+': coding without original verification')
print('Leads:',len(rows),'Sources:',len(list(csv.DictReader((p/'data/source_registry_v0.2.csv').open(encoding='utf-8')))))
print('Verification:',dict(collections.Counter(r['evidence_type'] for r in rows)))
print('Original creatives verified:',sum(r['verified_original_creative']=='yes' for r in rows))
print('Coding complete:',sum(r['coding_status']=='coded' for r in rows))
if errors:
 print('ERRORS:','; '.join(errors));sys.exit(1)
print('PASS: metadata structure is valid; this does not establish evidence completeness.')
