# Counterfactual Fairness Explanation Audit

Responsible AI research prototype for auditing whether machine learning decisions remain consistent under counterfactual changes of sensitive attributes.

## Research Problem
How can we measure and reduce unfair model behavior when only sensitive attributes change while other applicant characteristics remain fixed?

## Method
Baseline: Logistic Regression.
Improved: Counterfactual fairness adjustment that reduces sensitive attribute influence.

## Run
pip install -r requirements.txt
python experiments/run_experiment.py

## Metrics
- Accuracy
- F1 score
- Counterfactual fairness gap

## Disclaimer
Research prototype only.
