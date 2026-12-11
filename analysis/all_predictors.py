"""Run from the workshop root with uv run analysis/all_predictors.py."""
# /// script
# dependencies = ["pandas", "scikit-learn>=1.10", "threadpoolctl"]
# ///
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

data = pd.read_csv("data/participants.csv")
y = data.yr5_mort.to_numpy()
weights = data.wtmec4yr_adj_norm.to_numpy()
fold = data.fold.to_numpy()
features = data.drop(columns=["SEQN", "yr5_mort", "wtmec4yr_adj_norm", "fold"])
assert features.shape == (2978, 33) and not features.isna().any().any()
X = pd.get_dummies(features, drop_first=True, dtype=float)
folds = np.unique(fold)


def score(columns, train, test, C=np.inf):
    scaler = StandardScaler().fit(columns[train])
    model = LogisticRegression(alpha=1.0 / C, solver="lbfgs", tol=1e-10, max_iter=3000)
    model.fit(scaler.transform(columns[train]), y[train], sample_weight=weights[train])
    prediction = model.decision_function(scaler.transform(columns[test]))
    return roc_auc_score(y[test], prediction, sample_weight=weights[test])


def evaluate():
    rows = []
    full = X.to_numpy()
    for k in folds:
        test = fold == k
        train = ~test
        # Tune regularization only on the nine remaining folds.
        def inner_auc(C):
            scores, sizes = [], []
            for j in folds[folds != k]:
                valid = fold == j
                scores.append(score(full, train & ~valid, valid, C))
                sizes.append(valid.sum())
            return np.average(scores, weights=sizes)

        best = max([0.001, 0.01, 0.1, 1, 10, 100], key=inner_auc)
        rows.append(dict(fold=k, n=test.sum(), C=best,
                         Age=score(X[["Age"]].to_numpy(), train, test),
                         TAC=score(X[["TAC"]].to_numpy(), train, test),
                         all_33=score(full, train, test),
                         ridge_33=score(full, train, test, best)))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        results = evaluate()
    Path("outputs").mkdir(exist_ok=True)
    results.to_csv("outputs/all_predictors.csv", index=False)
    for name in ["Age", "TAC", "all_33", "ridge_33"]:
        print(name, np.average(results[name], weights=results.n))
