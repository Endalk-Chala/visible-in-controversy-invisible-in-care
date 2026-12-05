# Political advertising coding guide — v0.2 (DRAFT)

**Unit of analysis:** unique paid political advertisement *creative*. Preserve placement records separately. Never infer that a preview represents all placements.

## Gatekeeping / audit
- `creative_confirmed`: yes only when original full text/audio/video/image is accessible and manually examined.
- `somali_reference`: `explicit`, `implicit_with_evidence`, `absent`, `undetermined`. A visible Somali name, Muslim imagery, or appearance alone is NOT reliable evidence of Somali identity; describe evidence specifically and use `undetermined` when uncertain.
- `ethnic_generalization`: `individual_only`, `organization_only`, `group_generalization`, `none`, `unclear`.
- `legal_status_claim`: `allegation`, `charge`, `conviction`, `unverified_campaign_claim`, `no_legal_claim`, `mixed` (document every relevant claim separately when necessary).
- `theme_primary`: fraud, immigration, crime/public safety, welfare/government, healthcare/care, other.
- `frame`: accountability, danger/threat, taxpayer burden, corruption, belonging, care/contribution, other (multiple frames separately if coding permits).
- `emotional_appeal`: fear, anger, distrust, empathy, pride, none, ambiguous. Separate *manifest language* and interpretive coding.
- `target`: opponent and/or social group; code independently.
- `paid_for_by`: exact on-ad disclaimer, not the presumed beneficiary or donor.
- `media_modality`: video, audio, static image, text, mixed.
- `voice`: direct quotes from named actors, narrator, text overlay; preserve full words for internal coding but avoid republishing long copyrighted transcripts.
- `image_evidence`: timestamp/frame note and specific visible detail, no racial inference from appearance.

## Double coding and reliability
Pilot 15–20 diverse creatives (including negative cases and ambiguous ads); revise the codebook, freeze definitions, then independently double-code at least 20–25% of final sample, including ambiguous/explicit cases. Report raw agreement and category-appropriate Cohen's kappa or Krippendorff's alpha; disagreements are adjudicated after initial reliability calculation.

## Inference limits
An ad corpus measures message content, not audience exposure, persuasion, cultivation effects or caregiving outcomes. The sampling frame must be specified before reporting prevalence; do not compare raw counts across incomplete archives. No community guilt by association. Distinguish ads made by a PAC from contributions to the PAC and its donors' business interests.
