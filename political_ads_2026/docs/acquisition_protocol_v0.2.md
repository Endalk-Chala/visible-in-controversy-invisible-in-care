# Data acquisition protocol (preregister before full coding)

**Target scope**: Paid political advertising directed toward Minnesota during the 2026 election cycle, January 1–November 3, 2026. Discovery after Election Day is permitted, with date of retrieval captured. Include ads with fraud/immigration/public-safety subject matter and ads explicitly referencing Somali Minnesotans. Include a screened comparison frame of issue-matched ads that do not reference Somali identity. Record exclusions before sampling.

**Source hierarchy**: original paid creative and original placement record > official platform archive > verifiable third-party creative capture > contemporaneous journalism screenshot/quotation > narrative report only. Never label a journalistic paraphrase as a verified transcript.

**Collection**:
1. Freeze search expressions and sponsor list. Log platform, date searched, filters, results counts and pagination completeness in search_log.csv.
2. Query authorized Meta Ad Library API for US political/issue ads with `ad_reached_countries=['US']`, MN-related terms and known advertiser pages; preserve raw JSON and opaque page cursors when permitted. Meta's public docs require access approval and a token. Do not bypass authentication, access controls or rate limits.
3. Obtain Google/YouTube election ad records via available official download/export; preserve a separate placement table and original URL. Download original media only when permitted.
4. Use FCC political files for paid television provenance, *not as proof of full visual ad content*. Seek original TV creative through authorized station, PAC or public archive sources.
5. Record each external archive's snapshot date and whether it is a census, a subset or algorithmically selected sample.
6. Generate SHA-256 hashes for locally held permitted original files; keep inaccessible creative statuses and missing-data reasons.
7. Screen and deduplicate by stable first-party ad ID, then creative fingerprint, then human review. Record possible duplicates instead of silently merging.
8. Preserve campaign legal claims as claims, and check against court documents before reporting them as facts.

**Provenance and ethics**: Respect terms and copyright. Keep original copyrighted media in a controlled private archive when permitted; public GitHub should contain metadata, hashes, codebook, lawful links and *short excerpts only*. Do not upload identifying participant data, sensitive interview files, or proprietary video assets. No causal claims from descriptive message analysis.

**Stopping rule**: The corpus is complete only relative to explicitly defined sources/periods/search frame with documented query totals, results counts, deduplication and retrieval failures. Any incompleteness should be disclosed in the article.
