from pathlib import Path
import csv
import random

def generate(destination=None):
    destination = Path(destination or Path(__file__).with_name('customer-churn-training.csv'))
    rng = random.Random(20261228)
    rows=[]
    for i in range(12):
        tenure=rng.randint(3,58)
        tickets=rng.randint(0,8)
        spend=rng.choice([349,649,899,1099,1599,1999])
        recency=rng.randint(1,48)
        plan=rng.choice(['Basic','Pro','Enterprise'])
        rows.append([f'SYN{i+1:03}',tenure,tickets,spend,recency,plan,0])
    scores=[r[2]*.7+r[4]*.12-r[1]*.05+rng.uniform(-1,1) for r in rows]
    for i in sorted(range(len(rows)),key=lambda i:scores[i],reverse=True)[:5]:
        rows[i][-1]=1
    with destination.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['customer_id','tenure_months','support_tickets','monthly_spend_inr','last_login_days','plan_type','churned'])
        writer.writerows(rows)

if __name__ == '__main__':
    generate()
