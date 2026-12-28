# Responsible Churn Analytics
A decision-first assessment of whether a subscription business should use ML to prioritize voluntary retention outreach.

## Run
```bash
python -m pip install -r requirements.txt
python baseline.py
jupyter notebook baseline.ipynb
```
Read [problem framing](problem_framing_memo.md), [data card](responsible_data_card.md) and [risk register](risk_register.csv). The official starter sample has only 12 observations, so this is a pedagogical baseline, not evidence of production readiness. No personal identifiers are used as model features.


The starter CSV is included at the repository root. The baseline script writes refreshed metrics to the results directory.


## Repository files
Code, notebook(s), trained artifacts and observed evaluation outputs are directly browseable here. Rerunning the training or analysis scripts regenerates the nested data, results and artifacts directories where applicable.
