# Minnesota 2026 political advertising research corpus

**Project:** *Visible in Controversy, Invisible in Care: Political Advertising, Somali Representation, and Relational Interculturality in Minnesota*

**Status (December 4, 2026): DISCOVERY/ACQUISITION STAGE — NOT A COMPLETE AD CENSUS.**

## Synchronized data and documentation

- `data/ad_leads.csv`: **24 provisional discovered leads** (potential overlaps; not 24 original verified creatives).
- `data/ad_leads.jsonl`: structured JSONL mirror of 24 leads.
- `candidate_ads.csv`, `candidate_ads.jsonl`, and `data/starter_v0.1.csv`: preserved 18-lead starter representation.
- `data/collected_ads_batch_2026-12-04.csv`: enriched **15-row acquisition batch**, including source URL, ad IDs where available, spend/impression ranges, preview URLs, evidence status, notes, and checked date.
- `data/executed_collection_log_2026-12-04.csv`: extraction summary for seven archive/advertiser pages, not completion of eight planned official-archive searches.
- `data/collection_batch_summary.json` and `data/collection_batch_readme.md`: acquisition-stage limitations.
- `data/source_registry_v0.2.csv` and `source_registry.csv`: 14 source leads (not 14 verified ad creatives).
- `data/issue_search_plan.csv`: eight **not yet systematically executed** queries. Do not conflate initial archive exploration with full platform search completion.
- `data/coding_template.csv`, `data/ad_placements_template.csv`, `data/eligibility_screen_template.csv`, `data/search_log_template.csv`, and `data/collection_manifest.csv`: reproducible templates.
- `docs/issue_based_sampling_v0.3.md`: issue-first sampling design, explicitly including ads with and without Somali references.
- `docs/acquisition_protocol_v0.2.md`, `docs/codebook_v0.2.md`, and `docs/integration_design.md`: methods and conceptual linkage.
- `scripts/validate_corpus.py`, `scripts/audit_sampling_frame.py`, `scripts/meta_api_collector.py`, and `R/01_ad_corpus_summary.R`: validation, auditing, optional authenticated retrieval, and exploratory counts.

## Verification

- 24 potential leads; some overlap with acquisition batch.
- 15 enriched archive-grounded records from seven inspected pages.
- Five image or video-still previews inspected; **zero complete original media files independently verified and downloaded**.
- Zero substantively coded complete originals.
- One removed/otherwise inaccessible ad retained as a documented missing-content case.
- Source archives have heterogeneous coverage and incompatible count units; they are **not** a combined total.
- Political ad messages are not evidence that underlying allegations are true. Avoid collective attribution of individual cases to Somali Minnesotans.

## Run tests

```bash
cd political_ads_2026
python scripts/validate_corpus.py
python scripts/audit_sampling_frame.py
Rscript R/01_ad_corpus_summary.R
```

## Research separation and permissions

The original workforce data, `R/00_acquire_data.R`, and the project files on `main` are unchanged. The political advertising folder lives on the separate branch `research/political-ads-2026-v0.2`. Keep private interview data and restricted full audiovisual creatives out of this public repository.

For eventual research claims, report only a well-defined, audited sampling frame and distinguish source text/preview from independently confirmed full creative. A corpus of messages cannot establish voter exposure or cultivation effects by itself.
