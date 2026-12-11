# NIH R25 Machine Learning Practicum

Which tells you more about someone’s chance of dying in the next five years: their age, or a week of activity measured at their hip? Take a guess. Then give the paper to your agent and see if you can reproduce the answer.

This D-Lab practicum assumes you’ve had an introduction to supervised learning. Open this folder in your coding agent and start with the first lesson.

| Lesson | What you’ll do |
|---|---|
| [1. Send an Agent at a Paper](lessons/1_Paper_Replication.md) | Start with age and activity, then replicate the full study and compare results. |
| [2. Take the Model Apart](lessons/2_Take_the_Model_Apart.md) | Explore an activity-only model and build an interactive classification dashboard. |
| [3. Think Bigger](lessons/3_Think_Bigger.md) | Design one extension you’d actually want to run. |

Keep the work easy to find. Read the CSV in `data/`. Have the agent write runnable Python in `analysis/` and put generated tables or figures in `outputs/`. It can create those two folders as needed. Give it one prompt at a time. Read what it did before moving on.

The [data guide](lessons/1_Paper_Replication.md#dataset) describes the 33 predictors, outcome, participant ID, survey weight, and fold assignment.

Adapted for the NIH R25 workshop using [D-Lab’s Agentic AI for Research Workflows](https://github.com/dlab-berkeley/Agentic-AI-Research-Workflows) and [Python Machine Learning](https://github.com/dlab-berkeley/Python-Machine-Learning). [More from Berkeley D-Lab](https://dlab.berkeley.edu/)
