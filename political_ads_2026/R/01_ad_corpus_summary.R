# Exploratory source-lead counts only; NOT prevalence estimates or verified content coding.
# From the root of this corpus directory:
# install.packages(c("readr", "dplyr"))
library(readr);library(dplyr)
d <- read_csv("data/ad_leads.csv",show_col_types=FALSE)
cat("Potential ad descriptions/archived records:", nrow(d),"\n")
print(d |> count(evidence_type,sort=TRUE))
cat("Verified full original creatives:",sum(d$verified_original_creative=="yes",na.rm=TRUE),"\n")
cat("Do not use this unverified lead sheet to estimate the prevalence of Somali references.\n")
