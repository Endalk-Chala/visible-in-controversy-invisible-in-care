# Run from repository root in R. Requires internet and packages readr, dplyr, jsonlite.
# Pinned releases for reproducibility; raw files remain local.
options(timeout=1800)
dir.create("data/raw", recursive=TRUE, showWarnings=FALSE)
dir.create("data/derived", recursive=TRUE, showWarnings=FALSE)
fetch <- function(url, path) {
  if (!file.exists(path)) {
    tmp <- paste0(path, ".part")
    on.exit(unlink(tmp), add=TRUE)
    stopifnot(download.file(url, tmp, mode="wb") == 0, file.info(tmp)$size > 0)
    stopifnot(file.rename(tmp,path))
  }
  path
}
run <- function(name, expr) tryCatch({force(expr); message(name, ": complete")}, error=function(e) message(name, ": FAILED: ", conditionMessage(e)))
run("ACS PUMS", {
  z <- fetch("https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_pmn.zip","data/raw/acs_2020_2024_mn_person.zip")
  members <- unzip(z,list=TRUE)$Name
  member <- grep("\\.csv$",members,ignore.case=TRUE,value=TRUE)
  stopifnot(length(member)==1)
  p <- readr::read_csv(unz(z,member), col_types=readr::cols(.default=readr::col_character()))
  stopifnot(all(c("OCCP","ESR","AGEP","PWGTP","NATIVITY",paste0("PWGTP",1:80)) %in% names(p)))
  cna <- dplyr::filter(p,OCCP=="3603", ESR %in% c("1","2"), as.integer(AGEP)>=16)
  stopifnot(nrow(cna)>0)
  readr::write_csv(cna,"data/derived/acs_mn_nursing_assistants.csv")
})
run("CMS PBJ", {
  f <- fetch("https://data.cms.gov/sites/default/files/2026-06/5c2f045b-7246-457a-9fac-c7fb92f7c352/PBJ_dailynursestaffing_CY2026Q1.csv","data/raw/pbj_2026q1.csv")
  p <- readr::read_csv(f,col_types=readr::cols(.default=readr::col_character()))
  stopifnot("STATE" %in% names(p))
  mn <- dplyr::filter(p,STATE=="MN")
  stopifnot(nrow(mn)>0)
  readr::write_csv(mn,"data/derived/pbj_mn_2026q1.csv")
})
run("CMS providers", {
  f <- fetch("https://data.cms.gov/provider-data/sites/default/files/resources/328596835e6db31b2564cd733c3795f4_1786724150/NH_ProviderInfo_Aug2026.csv","data/raw/cms_providers_aug2026.csv")
  p <- readr::read_csv(f,col_types=readr::cols(.default=readr::col_character()))
  stopifnot("State" %in% names(p))
  mn <- dplyr::filter(p,State=="MN")
  stopifnot(nrow(mn)>0)
  readr::write_csv(mn,"data/derived/cms_providers_mn_aug2026.csv")
})
run("ACS population", {
  for (group in c("B01001","B05002","B05006")) {
    key <- Sys.getenv("CENSUS_API_KEY")
    url <- paste0("https://api.census.gov/data/2024/acs/acs5?get=NAME,group(",group,")&for=state:27",if(nzchar(key)) paste0("&key=",key) else "")
    x <- jsonlite::fromJSON(url)
    stopifnot(is.matrix(x),nrow(x)==2)
    d <- as.data.frame(x[-1,,drop=FALSE],stringsAsFactors=FALSE)
    names(d) <- x[1,]
    readr::write_csv(d,paste0("data/derived/acs_mn_",group,"_2024.csv"))
  }
})
