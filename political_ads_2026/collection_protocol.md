# Collection protocol v0.1 (historical)

**Population:** paid political advertisements aired, posted, or targeted to Minnesota in the 2026 election cycle (provisional window January 1–November 3, 2026). Include ads explicit about Somali identity or fraud/public safety/immigration related to Minnesota; capture a clearly defined comparison subset that does not explicitly mention Somali identity.

**Sampling frame:** Meta Ad Library; Google Political Ads Transparency Center; broadcast political files/linked campaign creatives; candidate and PAC channels. Newspaper reports are discovery tools, not substitutes for the ad. Record archive-specific omissions.

**Unit 1:** unique creative (same visual/audio/caption). **Unit 2:** placement/record (a creative's multiple deployments, platforms, targets). Do not treat ad record counts, unique creatives, and views as interchangeable.

**Required ad fields:** stable creative_id, placement_id, advertiser entity, paying organization, benefiting/opposed candidate, state/race, platform, original URL, archive snapshot timestamp, first/last shown, original file path, transcript, visual description, explicit/implicit/absent Somali reference, fraud frame, public safety frame, immigration frame, collective blame, evidence status, source citation and researcher note.

**Search strategy:** (Somali OR Somalis OR Somali-American OR immigrant OR refugee OR Ilhan Omar) AND (fraud OR gang OR crime OR taxpayer OR government) with ad archives; independently browse all 2026 Minnesota campaign advertisers and all fraud-themed ads to reduce keyword selection bias. Search also ads in which ethnicity is implied visually.

**Inclusion:** on-topic Minnesota election paid advertisement from 2026 with retrievable or contemporaneously documented creative. Exclude organic posts and unrelated fraud ads from other states. Store uncertain relevance as screening status, not as confirmed inclusion. Avoid duplicating news articles as ad creatives.

**Quality control:** two independent coders on at least a prespecified subset; reconcile ambiguities; report Cohen's kappa or Krippendorff's alpha as appropriate; explicitly code unknowns. Preserve original records and local file hashes if rights allow.

**Research inference:** ad content analyzes portrayals, not actual effects. To test effects add survey or experiment, with independent measurement of exposure. Keep the care workforce and interpersonal relationship streams separate until integrations are empirically supported.

**Superseded in sampling priority by:** `docs/issue_based_sampling_v0.3.md`, which is explicitly issue-first and does not condition discovery on Somali-reference terms.
