# NIH R25 Machine Learning Practicum

This workshop is built for D-Lab's upcoming R25 NIH program exploring using AI tools for the behavioral and social sciences. It specifically explores how to use machine learning to predict 5-year mortality in patients using demographic and movement related variables, based on a paper by [Smirnova et al., 2020](https://academic.oup.com/biomedgerontology/article/75/9/1779/5555985).

This workshop is designed to be "agent-forward": all computations are handed to an agent, but the workshop stops to ask questions and interrogate the analyses. This workshop is conceptually related to other D-Lab workshops on [Python Machine Learning](https://github.com/dlab-berkeley/Python-Machine-Learning) and [Agentic AI for Research Workflows](https://github.com/dlab-berkeley/Agentic-AI-Research-Workflows).

## Lessons
These are the lessons in the workshop:

| Lesson | What you’ll do |
|---|---|
| [1. Paper Replication](lessons/1_Paper_Replication.md) | Replicate the study’s findings and compare your results with the published numbers. |
| [2. ML Concepts](lessons/2_ML_Concepts.md) | Explore the data, cross-validate a model, and build an interactive dashboard to examine precision and recall. |
| [3. Think Bigger](lessons/3_Think_Bigger.md) | Extend the study by testing a new model, comparing performance across groups, or checking calibration. |

## Folder Structure

The [data guide](lessons/1_Paper_Replication.md#dataset) describes the 33 predictors, outcome, participant ID, survey weight, and fold assignment.

```text
NIH-R25-Machine-Learning/
├── README.md
├── lessons/    # Three workshop lessons in Markdown
├── data/
│   ├── participants.csv       # Workshop dataset
│   └── build_participants.R   # Rebuilds the CSV from the authors’ archive
├── analysis/   # Python scripts for the analyses
├── outputs/    # Results, figures, and interactive dashboards
└── images/     # Images for the workshop materials
```

## AI Disclosure

An AI tool drafted the first version of this workshop per a specification written by the author, in accordance with the D-Lab style guide. After review, the author drafted a new specification and had the AI model rewrite much of the workshop. Finally, the author closely reviewed each section, restructuring and rewriting individual components to improve clarity, tone, and pedagogical quality.

## Contributors

* Pratik Sachdeva
* GPT-6.2 Astra