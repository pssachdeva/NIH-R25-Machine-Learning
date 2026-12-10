# Send an Agent at a Paper

Smirnova and colleagues asked how well physical activity predicts five-year mortality in older adults. Let’s try the thing you’d probably do on your own first. Hand the paper to your agent. Give it a target and room to figure out the method.

> Read https://pmc.ncbi.nlm.nih.gov/articles/PMC7494021/ and the authors’ analysis at https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html. Reproduce the two single-predictor AUCs for age and total activity count using data/participants.csv. Work from participant rows. Save and run analysis/replicate.py. Show me the command, your two numbers, the paper’s numbers, and the part of the methods you followed. Stop there.

## 🥊 Challenge 1 · Check the Receipts

Open the script. Find the line that picks the test participants. Ask your agent to trace **one fold**. Which rows trained the model? Which rows got scored? Where did the survey weights enter?

✅ **Check:** Age should round to **0.758** and activity to **0.771**. If one misses, compare how the script combines the ten fold scores with how the authors do it. Rerun the script yourself. Can you get the same numbers without the conversation?

[Next: Take the Model Apart](2_Take_the_Model_Apart.md)
