"""Run from the workshop root with uv run analysis/nonlinear_models.py."""
# /// script
# dependencies = ["pandas", "scikit-learn>=1.10", "threadpoolctl"]
# ///
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import roc_auc_score
from threadpoolctl import threadpool_limits

from all_predictors import features, fold, folds, weights, y


def evaluate():
    X = pd.get_dummies(features, dtype=float).to_numpy()
    # Fixed settings, with shallow trees or large leaves to limit overfitting.
    models = {
        "boosting": HistGradientBoostingClassifier(
            max_iter=150, learning_rate=0.04, max_leaf_nodes=5,
            min_samples_leaf=35, l2_regularization=5, early_stopping=False,
            random_state=42),
        "forest": RandomForestClassifier(
            n_estimators=600, min_samples_leaf=15, max_features="sqrt",
            random_state=42, n_jobs=4),
    }
    rows = []
    for k in folds:
        test = fold == k
        train = ~test
        predictions = {}
        for name, model in models.items():
            model.fit(X[train], y[train], sample_weight=weights[train])
            predictions[name] = model.predict_proba(X[test])[:, 1]
        predictions["equal_blend"] = np.mean(list(predictions.values()), axis=0)
        row = dict(fold=k, n=test.sum())
        for name, scores in predictions.items():
            row[name] = roc_auc_score(y[test], scores, sample_weight=weights[test])
        rows.append(row)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        results = evaluate()
    Path("outputs").mkdir(exist_ok=True)
    results.to_csv("outputs/nonlinear_models.csv", index=False)
    for name in results.columns[2:]:
        print(name, np.average(results[name], weights=results.n))
