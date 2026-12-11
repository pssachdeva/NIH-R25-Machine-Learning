# Take the Model Apart

In Lesson 1, nine of the ten strongest individual predictors came from the accelerometer. How much can we learn about five-year mortality from **activity alone**?

We’ll proceed through this step-by-step, in a similar manner as we might in a traditional machine learning pipeline. We'll have an agent do the work, but we'll interrogate its results to help our conceptual understanding of machine learning.

## Set up the model

In **multivariable logistic regression**, several predictors contribute to predicting the probability of a binary outcome. Specifically, for a logistic model, these predictors combine linearly to generate that probability. Here, each participant gets a score between 0 and 1 - the probability - to predict 5 year mortality.

The paper assigned "folds" to each sample (see below) - we'll just reuse this for now. We'll also assign each sample the same weight. This lets us count people directly throughout the lesson. The paper used survey weights - they weighted samples differently based on the survey design - so our results may be slightly different from the paper.

First, run the following prompt:

> Write and run `analysis/activity.py` using `data/participants.csv`. Predict `yr5_mort` from all 20 [activity measures](1_Paper_Replication.md#activity-measures) together. Use `sPC6`, `ST`, `WT`, `MVPA`, `TAC`, `TLAC`, `SATP`, `ASTP`, and `TLAC_1` through `TLAC_12`. Hold out fold 1. Fit a scikit-learn pipeline with StandardScaler and L2-regularized logistic regression (C=1, lbfgs, max_iter=3000, tol=1e-10) on the other nine folds. Use no survey or class weights throughout this lesson. Save a reusable fitting function and print the number of participants used for training.

**Check:** You should have **2,679** training participants. Keep the same predictors and model settings for the rest of the lesson.

## 1. Exploratory Data Analysis: Correlations Among Predictors

Every machine learning pipeline begins with exploratory data analysis. We need to understand our features before diving into prediction.

In this case, we might expect a lot of structure among the activity features. For example, if someone accumulates a lot of activity over the whole day, would you expect them to be especially active in every two-hour window?

(Probably!).

Run the following prompt:

> Write and run `analysis/explore.py`. Save a Pearson correlation heatmap of the 20 activity measures across all participants as `outputs/correlations.png`. Use a color scale from −1 to 1 centered on zero. Keep the two-hour windows in chronological order and label them with clock times.

Open up the figure and interrogate it. First, find the row for TAC and observe how it behaves across the day. Which time windows have the strongest relationship with total activity? The correlation will quantify this for you.

**Check:** TAC and MVPA have a correlation of about **0.84**. If both rank highly on their own, what does that tell you about how much new information the second one adds?

### Stretch Activity: Build a correlation explorer

Agents are great at building artifacts that allow you to explore you data and analyses in novel ways. Run the following prompt:

> Turn the heatmap into a self-contained `outputs/correlations.html` that opens offline. Clicking a cell should reveal a scatterplot of those two measures, their definitions from Lesson 1, and their correlation. Color points by five-year outcome, use transparency for overlap, and let me toggle each outcome group. Recalculate the displayed correlation and sample size for the visible participants. Start with TAC and MVPA.

This is going to create an HTML artifact that we can use to have richer analyses of the correlations - specifically, allowing some degree of interactivity. Try customizing it!

## 2. Exploratory Data Analysis: Class Imbalance

What if we had a model that was "naive" - everytime it was given features, it would just say that the person would survive, no matter what. How accurate would this naive classifier be?

If the vast majority of people survive in 5 years, then this naive classifier might actually do pretty well! That's because the dataset contains class imbalance. Let's run a prompt to see if we're in that regime:

> Extend and run `analysis/explore.py`. Make a bar chart of five-year outcomes labeled with counts and percentages. Annotate it with the accuracy of always predicting survival. Save `outputs/outcomes.png`.


**Check:** Only **297 of 2,978** participants died within five years. This means that the naive classifier will achieve an accuracy of *90%*! So, if we came to you with a model that achieved 91% accuracy, would you still be impressed given that you know about the class imbalance?

## 3. Model Fitting: Train and Test Sets

The concept of training and test sets is one of the most foundational in machine learning. Imagine we have a trained model: if we deploy it, it will be run on data it has never seen before. This means that it must be able to *generalize* to unseen data. We simulate this process by splitting up data into training and testing - that is, data it can see, and data we use solely for evaluation its capacity to generalize.

In general, we'll find that a model will perform worse on the test set, because it's likely the test set will contain structure not observed in the training set. Run the following prompt:

> Run the original fold 1 split in `analysis/activity.py`. Calculate ROC AUC separately on the training and test participants using predicted probabilities. Print the two AUCs and their difference. Keep the fitted pipeline fixed while scoring both groups.

**Check:** Training AUC is about **0.768** and test AUC is **0.719**. How do you interpret this? Notice that the test AUC is worse. Do you feel like the model might still be trustworthy though, or does it show signs of overfitting?

## 4. Model Fitting: Cross-Validation

Sometimes, we need to choose *hyperparameters*, which are settings we need to specify before we can fit the model itself. Since the training data is used to fit the model parameters, how do we choose hyperparameters?

Often, we use a validation set, which is a kind of "pre-test" set. We can scale up this concept into "cross-validation" which ensures that we pick hyperparameters based on the entire data distribution we have access to.

In **ten-fold cross-validation**, we split the data up into ten groups ("folds"). Each fold takes a turn as the validaion set. Thus, as a consequence, every participant gets one prediction from a model trained without them. Run the following prompt:

> Extend and run `analysis/activity.py`. Hold out each existing fold in turn, fitting a fresh pipeline on the other nine. Save one row per participant in `outputs/activity_predictions.csv` with `SEQN`, `fold`, `yr5_mort`, and the held-out probability `score`. Verify that every ID occurs exactly once. Plot the ten test AUCs as labeled dots, with a line for their arithmetic mean. Save `outputs/fold_auc.png`.

**Check:** The mean is **0.744**. Fold 9 gives **0.647** and fold 10 gives **0.814**. Imagine two teams each ran just one of those splits. What might they tell you about the same model?

### Stretch: Cross-validation Simulator

Try building the following artifact!

> Build `outputs/folds.html` as a self-contained offline visualization using the saved predictions. Draw one dot per participant in ten fixed groups. Add Back, Next, and Reset controls to step through the folds. Highlight the current test group and label the training and test counts. Reveal each fold’s AUC as we go, along with the running mean and how many people have received a test prediction. Finish with the same plot as `fold_auc.png`.

Step from fold 9 to fold 10. How much does the final fold move the average?

## 5. Model Evaluation: Precision and Recall

Let's say we deploy this model, and we invite participants to a follow-up study based on their scores. We need to make a decision on who to invite - this means setting a threshold. Specifically, flag everyone with a score at or above a chosen **threshold**. 

What happens to the invitation list if we lower it from 20% to 10%? How does that affect accuracy? There is a tradeoff here with respect to how many people we mistakenly invite, and how many people we fail to invite that we should have.

We have metrics to assess this! Run the following prompt:

> Write and run `analysis/evaluate.py` using the saved held-out scores. Save `outputs/thresholds.png` with side-by-side confusion matrices at 0.20 and 0.10. Label rows by actual outcome and columns by invitation status. Show counts in people and annotate each matrix with precision and recall. Add a precision-recall curve with both thresholds marked. Keep the scores fixed.

At 20%, we invite 347 people, including 107 who died within five years. The same 107 people appear in two different fractions.

We can quantify this performance with two main metrics:

- **Precision:** Of everyone invited, how many died within five years? **107 / 347 = 31%**.
- **Recall:** Of everyone who died within five years, how many did we invite? **107 / 297 = 36%**.

At 10%, we invite **979** people and reach **200** of the 297 who died. Calculate both fractions before checking the figure. What did the extra 632 invitations buy?

Precision and Recall are basically reflections of how much we want to balance false positives and false negatives.

## 🥊 Challenge 2: Build an Interactive Classification Dashboard

OK, let's try something bigger and more ambitious. Agents can unlock pretty powerful tools to interact with our data. So we try the following:

> Combine the last two figures into one self-contained `outputs/dashboard.html` that works offline. Use the saved held-out scores without refitting. Let the slider step through every distinct score using full precision, plus the preset thresholds. Start at 0.20 and add buttons for 0.10, 0.20, and 0.50. As I move the slider, update the invitation count, confusion matrix, precision, recall, accuracy, and highlighted points on both curves. Keep the full curves and AUC visible. Show precision as undefined when nobody is invited. Include a button that chooses the highest threshold that reaches at least half of all deaths. Save the code that builds the dashboard in `analysis/`.

**Test your dashboard.** At 0.20, check the counts against Section 5. Then move the slider to 0.50. Accuracy rises, but only **15 of 297** deaths are flagged. Why does AUC stay fixed?

**Compare with a neighbor.** Suppose you can send at most 600 invitations. Can you reach half of the people who died? Use the dashboard to defend your answer with an invitation count and a recall value.
