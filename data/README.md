# About the Data

One row per participant in Smirnova and colleagues’ NHANES 2003–06 analysis cohort. Participants were 50 to under 85 and had at least three valid accelerometer days. The CSV comes from the authors’ processed cohort. We added the fold column using their R sampling method and seed. [Paper](https://pubmed.ncbi.nlm.nih.gov/31504213/) · [Archived data object](https://github.com/andrew-leroux/rnhanesdata/blob/b67cff02c33744dff7eb7400c7d42bbc4011ca31/vignettes/data_analysis_svy_adj.Rds)

| Field | Meaning |
|---|---|
| SEQN | Participant ID |
| Age | Age in years at examination |
| TAC | Total accelerometer activity count, scaled by the cohort standard deviation |
| yr5_mort | 1 if the participant died within five years, 0 if they survived |
| wtmec4yr_adj_norm | Adjusted, normalized four-year examination survey weight |
| fold | Held-out group, numbered 1–10 |

[Authors’ analysis and cohort exclusions](https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html)
