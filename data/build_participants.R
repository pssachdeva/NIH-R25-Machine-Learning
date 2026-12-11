# Run from the repository root with R 3.6 or later.
archive <- "https://raw.githubusercontent.com/andrew-leroux/rnhanesdata/b67cff02c33744dff7eb7400c7d42bbc4011ca31/vignettes/"
path <- tempfile(fileext = ".Rds")
download.file(paste0(archive, "data_analysis_svy_adj.Rds"), path, mode = "wb")
cohort <- readRDS(path)$variables

# ind_vars in vignette_prediction.Rmd. Activity measures are already scaled.
predictors <- c(
  "Age", "Gender", "Race", "EducationAdult", "SmokeCigs", "DrinkStatus",
  "BMI_cat", "Diabetes", "CHF", "CHD", "Stroke", "Cancer", "MobilityProblem",
  "sPC6", "ST", "WT", "MVPA", "TAC", "TLAC", "SATP", "ASTP", paste0("TLAC_", 1:12)
)
participants <- cohort[c("SEQN", predictors, "yr5_mort", "wtmec4yr_adj_norm")]

# Reproduce the original stratified split with R's pre-3.6 sampler.
# R warns about the historical sampler's nonuniformity.
set.seed(1244, sample.kind = "Rounding")
participants$fold <- NA_integer_
for (outcome in 0:1) {
  rows <- sample(which(participants$yr5_mort == outcome))
  participants$fold[rows] <- ceiling(seq_along(rows) / ceiling(length(rows) / 10))
}
stopifnot(nrow(participants) == 2978, ncol(participants) == 37,
          !anyDuplicated(participants$SEQN), !anyNA(participants))
write.csv(participants, "data/participants.csv", row.names = FALSE)
