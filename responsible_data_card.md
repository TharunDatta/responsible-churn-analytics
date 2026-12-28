# Responsible data card
| Item | Assessment |
|---|---|
| Source | Official starter CSV distributed with the learning task |
| Scope | 12 rows; one row/customer; 6 non-target fields including ID; 5 churn labels and 7 non-churn labels |
| Provenance | No collection period, jurisdiction, sampling frame, documentation of real vs synthetic origin, data controller, or license provided |
| Consent | Unknown; use only locally for educational evaluation; synthetic de-identified-looking identifiers do not establish permission for real outreach |
| Schema | customer_id (excluded ID), tenure_months, support_tickets, monthly_spend_inr, last_login_days, plan_type, churned (binary target) |
| Sensitive attributes | No explicit sensitive demographic attributes present. Spend and plan may proxy socioeconomic position; do not infer protected characteristics or make adverse decisions |
| Missingness | Measured in notebook; absence of missing values in twelve rows does not guarantee future data quality |
| Leakage | customer ID excluded; target never input; verify tenure, tickets, spend and recency predate the target window; no timestamps available to prove this |
| Split | Leave-one-out evaluation for illustration; preprocess separately within each fold. Future time-based splits and customer grouping required with real logs |
| Representation | Extremely small and potentially unrepresentative. Label and category balance reported by script; evaluation uncertainty is substantial |
| Retention | Keep only minimal authorized features, never direct contact details; delete temporary working copies under data governance policy |
| Intended use | Learning and design of opt-in retention-review workflow, not real decision-making |
| Limitations | No real outcomes, consent history, time windows, subgroup data, causal effects or predictive calibration evidence; no production claims |
