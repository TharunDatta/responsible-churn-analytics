# Responsible data card
| Item | Assessment |
|---|---|
| Source | Original deterministic synthetic fixture generated with generate_data.py, seed 20261228 |
| Scope | 12 rows; one row per fictional customer; 6 non-target fields including ID; 5 churn labels and 7 non-churn labels |
| Provenance | Generated fictional values, not collected from individuals; outcomes assigned using an illustrative score and seeded noise; no actual observation dates |
| Consent | No real individuals or actual customer data; identifiers are artificial. Do not use for actual outreach |
| Schema | customer_id (excluded ID), tenure_months, support_tickets, monthly_spend_inr, last_login_days, plan_type, churned (binary target) |
| Sensitive attributes | No explicit sensitive demographic attributes present. Spend and plan may proxy socioeconomic position; do not infer protected characteristics or make adverse decisions |
| Missingness | Measured in notebook; absence of missing values in twelve rows does not guarantee future data quality |
| Leakage | customer ID excluded; target never input; features determine the illustrative label by design; no observed time windows. Real deployment would require timestamp validation |
| Split | Leave-one-out evaluation for illustration; preprocess separately within each fold. Future time-based splits and customer grouping required with real logs |
| Representation | Extremely small and deliberately fictional; not representative. Label and category balance reported by script; evaluation uncertainty is substantial |
| Retention | Keep only minimal authorized features, never direct contact details; delete temporary working copies under data governance policy |
| Intended use | Learning and design of opt-in retention-review workflow, not real decision-making |
| Limitations | No real outcomes, consent history, time windows, subgroup data, causal effects or predictive calibration evidence; no production claims |
