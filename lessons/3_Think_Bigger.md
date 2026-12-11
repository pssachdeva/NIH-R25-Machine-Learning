# Think Bigger

With an agent, building on existing research, or testing your own ideas is easier than ever. The key part is knowing how to ask the right question, and this takes practice. So let's practice!

## 🥊 Challenge 3: Make a Research Bet on Extending this Study

Try extending the study, improving on the results, challenging them, etc. Here are some ideas you can try:

- **Would a mobility question help?** Two people might have the same activity count, but only one reports difficulty walking. Look for a baseline mobility item in both NHANES cycles. How many people answered it?
- **Assessing temporal generalizability.** Train a model on 2003-2004, and test on 2005-2006. How does the model behave?
- **Improving prediction quality using all variables:** The authors only considered groups of variables to predict the outcome. But, can you use *all* variables to improve prediction accuracy?
    - Try simple models. You'll probably find that you can't improve performance. Why?
    - Try an ensemble model (ask the agent!). Can you do better? Maybe a better model can leverage all the the relationships effectively to improve performance!
- **Does the model work equally well for everyone?** Compare model performance across different demographic groups - gender, race, age, etc. Are some groups harder to predict?
- **Can we explain predictions?** Look up explainability techniques, like SHAP values. Use them to identify how specific variables drive specific predictions. Do they agree with the univariate analysis?
- **Is the model calibrated?** Look at the probability predictions: a 20% chance should generally mean that 20% of the time, the patient dies in 5 years. If this is not true, the model is not *calibrated*. Assess the calibration of your models.

These are just some suggestions, but you can try other ideas you can think of!