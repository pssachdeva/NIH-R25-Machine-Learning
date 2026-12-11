# Send an Agent at a Paper

In this workshop, we'll be working with a [paper](https://academic.oup.com/biomedgerontology/article/75/9/1779/5555985) by Smirnova et al. that asks how well physical activity predicts five-year mortality in older adults.

The capabilities of AI models allows us to engage with this paper in new ways. For example, one of the first things we can now do with a paper is simply to task an agent to try and reproduce its results. In many cases this is feasible, particularly if the data is available online.

## Dataset

We've obtained the dataset for this paper and placed it within this repository in [this CSV file](../data/participants.csv). The dataset contains one row for each of the 2,978 participants in the 2003-06 National Health and Nutrition Examination Survey (NHANES) cohort analyzed by Smirnova et al. Participants were 50 to under 85 years old and wore an accelerometer for at least 10 hours on each of at least three days. The CSV includes all **33 predictors** from [Table 1](https://academic.oup.com/biomedgerontology/article/75/9/1779/5555985) of the original paper. 

**Our goal:** predict mortality - whether each patient will die within five years - using the available predictors. The main goal of this paper, in particular, was to assess whether movement based variables are predictive of mortality (the authors found that they did).

We have the following predictors available to us:

### Participant characteristics

| Predictor | Meaning |
|---|---|
| Age | Age in years at examination |
| Gender | Gender as recorded in the authors’ data |
| Race | Race and ethnicity category |
| EducationAdult | Highest level of education |
| SmokeCigs | Cigarette smoking status |
| DrinkStatus | Alcohol consumption category |
| BMI_cat | Body mass index category |
| Diabetes | Diabetes history |
| CHF | Congestive heart failure history |
| CHD | Coronary heart disease history |
| Stroke | Stroke history |
| Cancer | Cancer history |
| MobilityProblem | Reported mobility difficulty |

### Activity measures

The authors normalized each of these 20 measures by dividing them by the cohort standard deviation. For example, a one-unit increase in `WT` represents one standard deviation of wear time.

| Predictor | Meaning |
|---|---|
| TAC | Total accelerometer activity count |
| TLAC | Total log activity count |
| TLAC_1 through TLAC_12 | Total log activity count in 12 consecutive two-hour windows, starting at midnight |
| WT | Accelerometer wear time |
| ST | Time below 100 activity counts per minute, including sleep and nonwear |
| MVPA | Time spent in moderate to vigorous physical activity |
| SATP | Probability of switching from sedentary time, sleep or nonwear to activity |
| ASTP | Probability of switching from activity to sedentary time, sleep or nonwear |
| sPC6 | Day-to-day variation in activity differences between selected time windows, a proxy for the sixth principal component |

### Outcome and study design

These are not predictors, but columns in our dataset that are important. In particular, the "fold" corresponds to a "cross-validation fold" which we will explore later.

| Field | Meaning |
|---|---|
| SEQN | Participant ID |
| yr5_mort | 1 if the participant died within five years, 0 if they survived |
| wtmec4yr_adj_norm | Adjusted, normalized four-year examination survey weight |
| fold | Held-out group, numbered 1–10 |

## 🥊 Challenge 1 — Replicate the Paper

### Start with age and activity

Which would you expect to predict five-year mortality better: a person's age or their total activity count (TAC)? Formulate a hypothesis. 

Then, open the workshop folder in your preferred agentic tool and run this prompt:

> Read [the paper](https://academic.oup.com/biomedgerontology/article/75/9/1779/5555985) and use `data/participants.csv` to replicate just the Age and TAC rows of Table 1 in Python. Fit each predictor separately. Save and run `analysis/replicate.py`. Show me a two-row table with the published AUC, your calculated AUC, and the difference. Save it as `outputs/age_vs_tac.csv` and stop there.

A higher AUC means the model is better at ranking participants who died within five years above those who survived. Which predictor won, and by how much?

✅ **Check:** The authors reported an AUC of **0.758** for age and **0.771** for TAC, a difference of **0.013**. This means that activity can predict mortality slightly better than age!

Did you get the same result? Why or why not? You can ask the agent if you got a difference.

### Replicate the full study

The authors, in their analysis, fit a variety of "univariate" models - using one feature for prediction. We did this above, using TAC and age, and found that TAC beat age in predicting mortality. 

But what about all the other predictors? Let's replicate the whole first analysis in the study. Run the following prompt:

> Extend `analysis/replicate.py` and run it to replicate the full study from `data/participants.csv`. Follow [the paper](https://academic.oup.com/biomedgerontology/article/75/9/1779/5555985) and [the authors’ analysis](https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html). Reproduce every table and figure the data support. Flag anything you can’t reproduce and explain what’s missing. Save the results in `outputs/`, including these three files.
>
> - `predictor_rankings.csv` — Compare published and replicated ranks and AUCs for all 33 predictors, each evaluated on its own.
> - `model_comparison.png` — Plot published and replicated AUCs for the models with and without activity measures. Label the gain in AUC for each comparison.
> - `replication.md` — Write a one-page summary of which findings held up, where the numbers differed, and whether those differences change the conclusions. Link to the supporting tables and figures.

First, open the figure that the agent produces. How much did activity measures improve the model? Next, check the rankings. How many of the top ten predictors measured physical activity?

✅ **Check:** The paper reported an increase from **0.798** to **0.838** in AUC. TAC was the best predictor, and activity measures accounted for **nine of the top ten** predictors. Did you find something similar? Why or why not?

We have replicated a portion of this study! Next, we're going to [dive deeper into ML concepts](2_ML_Concepts.md) using this dataset.
