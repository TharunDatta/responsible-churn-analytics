from pathlib import Path
import json
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, average_precision_score, roc_auc_score

ROOT = Path(__file__).resolve().parent
def run():
    df = pd.read_csv(ROOT / 'customer-churn-training.csv')
    X = df.drop(columns=['customer_id', 'churned'])
    y = df.churned
    num = ['tenure_months','support_tickets','monthly_spend_inr','last_login_days']
    prep = ColumnTransformer([('numeric', StandardScaler(), num), ('plan', OneHotEncoder(handle_unknown='ignore'), ['plan_type'])])
    model = make_pipeline(prep, LogisticRegression(C=1, max_iter=1000))
    probs = cross_val_predict(model, X, y, cv=LeaveOneOut(), method='predict_proba')[:,1]
    rule = ((X.support_tickets >= 3) & (X.last_login_days >= 10)).astype(int)
    # Fold-local majority, not prevalence learned from held-out labels.
    majority = [int(y.drop(index=i).mean() > .5) for i in y.index]
    def scores(pred, p=None):
        tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0,1]).ravel()
        out = dict(accuracy=accuracy_score(y,pred), precision=precision_score(y,pred,zero_division=0), recall=recall_score(y,pred,zero_division=0), f1=f1_score(y,pred,zero_division=0), confusion_matrix=[[int(tn),int(fp)],[int(fn),int(tp)]], hypothetical_cost_inr=int(100*fp+500*fn))
        if p is not None: out.update(roc_auc=roc_auc_score(y,p), average_precision=average_precision_score(y,p))
        return out
    results = {'n':len(df),'labels':{str(k):int(v) for k,v in y.value_counts().items()}, 'missing':df.isna().sum().to_dict(),'majority':scores(majority),'rule':scores(rule),'logistic':scores(probs>=.5,probs),'uncertain_review_count':int(((probs>=.35)&(probs<=.65)).sum()), 'warning':'Illustrative leave-one-out scores on 12 rows only; not production validation.'}
    (ROOT/'results').mkdir(exist_ok=True)
    (ROOT/'results/metrics.json').write_text(json.dumps(results,indent=2))
    print(json.dumps(results,indent=2))
    return results
if __name__ == '__main__': run()
