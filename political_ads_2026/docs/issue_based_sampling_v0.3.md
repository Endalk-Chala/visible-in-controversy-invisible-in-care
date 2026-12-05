# Issue-based sampling frame, v0.3 (December 2026)

## Research decision
**Include paid political advertisements about fraud, government-program integrity/oversight, immigration, or crime/public safety in Minnesota's 2026 election cycle, whether or not Somali identity is mentioned.** The Somali-reference variable is assigned only **after** the ad has been screened for inclusion. This prevents selecting on the outcome being studied.

## Target population and observation unit
- Population: Unique paid political advertisement creatives intended for Minnesota voters, first distributed January 1–November 3, 2026, and covering at least one of the four issues above.
- Geographic eligibility requires explicit Minnesota targeting, a Minnesota state/local race or issue, or verified Minnesota placements. Mere mention of Minnesota is insufficient.
- Unit: unique *creative* (distinct combination of audiovisual/text message and key visuals); placements and archive records are separate tables. Multiple placements may carry one creative.
- Sponsor eligibility: candidate committees, parties, PACs, independent expenditure organizations, or other identifiable paid political advertisers. Include sponsors across affiliations. Exclude organic news reports, earned coverage, unpaid posts, and editorials unless a paid-ad placement is verified.
- Comparison frame: all eligible issue-focused ads **without** Somali references, rather than an equal-size manually chosen set. If a later sample is required, stratify by issue, sponsor category, platform, and month, documenting probabilities.

## Search, retrieval and record linkage
1. Log every platform query, including unsuccessful searches and complete pagination/retrieval counts. Use English issue term families below, plus verified sponsor and ad IDs; expand via pilot and document changes.
2. Search Meta/Google/YouTube, campaign-hosted originals and verifiable creative archives. Broadcast buys in FCC public files are provenance leads, not necessarily accessible creatives.
3. Archive discovered placements in `data/ad_placements.csv`; assign every creative a stable `creative_id`, linking its source `record_id` and optional placement IDs.
4. Do **not** equate platform 'ad records' with unique creative messages. Deduplicate on original creative/asset hash where permitted; otherwise compare transcript, frame captures and duration manually. Preserve uncertainty in duplicate review.
5. Apply two-step eligibility: issue and Minnesota scope *before* Somali-reference classification. Keep an exclusion log.
6. Distinguish `not_found`, `not_accessible`, `secondary_only`, `full_original_verified`, `unresolved` evidence states. Never code audio/visual characteristics from journalistic paraphrases.
7. Freeze the complete retrieval frame for quantitative prevalence. If incomplete, report within-frame descriptive results rather than population claims.

## Search-term families (starting vocabulary; not exhaustive)
- Fraud/accountability: fraud; stolen taxpayer money; waste; corruption; misuse of funds; Medicaid fraud; social services; Feeding Our Future; oversight.
- Immigration: immigrant; immigration; refugee; border; deportation; sanctuary; asylum.
- Public safety: crime; gangs; violence; safety; law enforcement; prosecution.
- Care/health: nursing home; elder care; Medicaid; healthcare; caregiver; home care (inclusion requires relevant political issue content).
- Identity-sensitive *discovery supplement* only: Somali; Somalis; Somali Minnesotans. **Never use these terms as the sole inclusion pathway**; merge results with issue-term searches and label supplementary retrievals.

## Comparisons planned
- Across **eligible ads**: proportion with explicit Somali references vs implied/none/undetermined, with clear denominators.
- Within issue strata (especially fraud and public safety): rates of collective attribution, threat framing, taxpayer-burden framing, specific legal claims and visuals, stratified by identity-reference category.
- Time, platform and sponsor type as descriptive covariates; do not infer voter exposure from creative-level counts.
- If spend/impression data exist, report ranges at placement level with platform-specific caveats; never turn missing ranges into zeros.

## Sampling audit and stopping
Every platform has a query log and coverage assessment. A search 'complete' flag means all accessible pages returned *for the documented queries*, not all ads that existed. Record retrieval failures, archive snapshot dates, platform-specific restrictions and source gaps. Don't set a universal arbitrary article/ad count. If feasible, code the census of accessible creatives; otherwise draw a reproducible sample with inclusion probabilities recorded.

## Human coding and ethics
Use codebook v0.2 (and subsequent validated versions). Code explicit vs implicit-with-specific-evidence vs absent vs undetermined after eligibility. Distinguish fraud allegations, charges, convictions and campaign allegations. Somali identity is not proof of association with fraud. No cultivation or persuasion causal inference without audience exposure/outcome research. Keep copyrighted assets private as allowed and public repos limited to metadata and permitted links.
