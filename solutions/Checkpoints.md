# Checkpoints

**1 · Check the Receipts.** Age 0.757607. Activity 0.771090. Compute survey-weighted AUC within each held-out fold, then average the ten values in proportion to fold size. Pooling all scores before computing AUC answers a slightly different question.

**2 · Investigate a Miss.** With both predictors, logistic regression scores 0.791302 and the forest scores 0.795642. Among their top 298, the models catch 103 and 97 deaths, respectively. A model can rank pairs better overall and catch fewer deaths at this one cutoff. People in either error group can have the same age and activity as people the model got right.

**3 · Make a Research Bet.** One option is to trace the authors’ baseline `MobilityProblem` variable back to its survey question. Join on `SEQN`, check for missing responses, and compare models with and without mobility on exactly the same people and folds.
