# Send an Agent at a Paper

Smirnova and colleagues asked how well physical activity predicts five-year mortality in older adults. Let’s try the thing you’d probably do on your own first. Hand the paper to your agent. Give it a target and room to figure out the method.

## About the Data

The [workshop CSV](../data/participants.csv) has one row per participant in Smirnova and colleagues’ NHANES 2003–06 analysis cohort. Participants were 50 to under 85 and had at least three valid accelerometer days. The CSV comes from the authors’ processed cohort. We added the fold column using their R sampling method and seed. [Paper](https://pubmed.ncbi.nlm.nih.gov/31504213/) · [Archived data object](https://github.com/andrew-leroux/rnhanesdata/blob/b67cff02c33744dff7eb7400c7d42bbc4011ca31/vignettes/data_analysis_svy_adj.Rds)

| Field | Meaning |
|---|---|
| SEQN | Participant ID |
| Age | Age in years at examination |
| TAC | Total accelerometer activity count, scaled by the cohort standard deviation |
| yr5_mort | 1 if the participant died within five years, 0 if they survived |
| wtmec4yr_adj_norm | Adjusted, normalized four-year examination survey weight |
| fold | Held-out group, numbered 1–10 |

[Authors’ analysis and cohort exclusions](https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html)

The underlying CDC/NCHS survey data are generally in the public domain. The NCHS public-use agreement permits statistical analysis and reporting and prohibits attempts to identify participants. The authors’ processed data package lists GPL v3 or later. [CDC citation guidance](https://wwwn.cdc.gov/Nchs/Nhanes/Nhanescitation.Aspx) · [NCHS data use agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html) · [Package license declaration](https://github.com/andrew-leroux/rnhanesdata/blob/b67cff02c33744dff7eb7400c7d42bbc4011ca31/DESCRIPTION)

## Try It

> Read https://pmc.ncbi.nlm.nih.gov/articles/PMC7494021/ and the authors’ analysis at https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html. Reproduce the two single-predictor AUCs for age and total activity count using data/participants.csv. Work from participant rows. Save and run analysis/replicate.py. Show me the command, your two numbers, the paper’s numbers, and the part of the methods you followed. Stop there.

## 🥊 Challenge 1 · Check the Receipts

Open the script. Find the line that picks the test participants. Ask your agent to trace **one fold**. Which rows trained the model? Which rows got scored? Where did the survey weights enter?

✅ **Check:** Age should round to **0.758** and activity to **0.771**. If one misses, compare how the script combines the ten fold scores with how the authors do it. Rerun the script yourself. Can you get the same numbers without the conversation?

[Next: Take the Model Apart](2_Take_the_Model_Apart.md)
