#!/usr/bin/env python3
"""Optional authorized Meta Ad Library API collector. Requires pip install requests.
No credentials, tokens or private raw results should be committed to GitHub.
Example: META_AD_LIBRARY_TOKEN=... python scripts/meta_api_collector.py --query Somali
See official Meta developer documentation for permitted fields and access.
"""
import os,argparse,json,pathlib,sys
try:import requests
except ImportError:sys.exit('Install requests: pip install requests')
p=argparse.ArgumentParser();p.add_argument('--query',required=True);p.add_argument('--max-pages',type=int,default=5);p.add_argument('--out',default='data/raw_private/meta_search.jsonl');a=p.parse_args()
token=os.getenv('META_AD_LIBRARY_TOKEN')
if not token:sys.exit('Provide authorized META_AD_LIBRARY_TOKEN environment variable; no requests sent.')
out=pathlib.Path(a.out);out.parent.mkdir(parents=True,exist_ok=True)
url='https://graph.facebook.com/v27.0/ads_archive'
params={'access_token':token,'ad_type':'POLITICAL_AND_ISSUE_ADS','ad_reached_countries':'["US"]','search_terms':a.query,'fields':'id,ad_creation_time,ad_delivery_start_time,ad_delivery_stop_time,page_id,page_name,ad_creative_bodies,ad_creative_link_titles,ad_snapshot_url,spend,impressions,demographic_distribution','limit':100}
with out.open('a',encoding='utf-8') as f:
 for i in range(a.max_pages):
  r=requests.get(url,params=params,timeout=40);r.raise_for_status();body=r.json()
  if 'error' in body:raise RuntimeError(body['error'].get('message','API error'))
  for row in body.get('data',[]):f.write(json.dumps({'query':a.query,'platform':'Meta','raw':row},ensure_ascii=False)+'\n')
  nxt=body.get('paging',{}).get('next')
  if not nxt:break
  url=nxt;params=None
print('API request finished. Review private file, permitted data uses and scope before research import.')
