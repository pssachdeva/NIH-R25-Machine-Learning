# Take the Model Apart

## Look at the People First

> Write and run analysis/explore.py. Count people and five-year deaths. Make a two-row table showing median age and median activity for people who survived and people who died. Use ordinary sample counts and medians. Stop after the table.

✅ **Check:** There are 297 deaths among 2,978 people. Median age is about 76 among those who died and 64 among survivors. Median activity is 0.96 and 1.79, respectively, in the archive’s scaled units.

🔔 **Question:** If you predicted “survived” for everyone, you’d be about 90% accurate. How many deaths would you catch?

## Build a Classifier

> Write and run analysis/classify.py. Use age and activity together to predict five-year death. Fit logistic regression without a penalty, then a random forest with 300 trees, both features available per split, minimum leaf size 30, and seed 42. Reuse the replication’s folds and weights for both models. Save one held-out probability per model per person in outputs/predictions.csv alongside their ID. Report both AUCs and stop.

Open the part of the script that scores a fold. Look for the equivalent of these lines. Check that `X` contains only `Age` and `TAC`.

```python
model.fit(X[train], y[train], sample_weight=w[train])
score[test] = model.predict_proba(X[test])[:, 1]
```

**AUC** asks how often a person who died ranks above a survivor in a randomly drawn pair, with half credit for ties. The paper weights those comparisons. Both models land around 0.79. What helped more: adding activity to age, or switching algorithms?

## Pick a Cutoff

> In analysis/errors.py, use the saved predictions. Imagine we have 298 invitations for a follow-up study. For each model, flag the 298 highest scores, breaking ties by ascending ID. Join the outcomes by ID. Count true positives, false positives, false negatives, and true negatives in people. Then try 596 invitations. Keep the scores fixed. Run the script.

At 298 invitations, logistic regression flags **103** people who died and **195** who survived. It misses **194** deaths. **Precision** asks how many flagged people died (103/298). **Recall** asks how many of all deaths we flagged (103/297). Both are about 35% here. What happens at 596? Why does AUC stay put?

## 🥊 Challenge 2 · Investigate a Miss

> Add one table to analysis/errors.py for the logistic model at 298 invitations. Show the count and median age and activity in each confusion-matrix cell. Compare false negatives with true positives, then false positives with true negatives. Give me one pattern supported by the table and one possible explanation we’d need new data to test. Stop before fitting anything else.

Does the explanation follow from the data? Age and activity help explain why someone got a particular **score**. They tell us much less about why that person died or survived.

[Next: Think Bigger](3_Think_Bigger.md)
