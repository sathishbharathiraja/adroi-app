import csv
import random
import numpy as np

# Generate 100 rows of synthetic ad history data
headers = ['ad_id', 'keyword', 'budget', 'cpc', 'clicks', 'conversions', 'revenue', 'spend', 'roi']
data = []
keywords = ['AI Tools', 'Cloud Computing', 'Data Analytics', 'Machine Learning', 
            'Automation Software', 'Digital Marketing', 'SaaS Platform', 'Tech Solutions']
for i in range(100):
    budget = round(random.uniform(100, 5000), 2)
    cpc = round(random.uniform(0.5, 10), 2)
    clicks = random.randint(10, max(10, int(budget / max(cpc, 0.01))))
    spend = round(clicks * cpc, 2)
    conversions = random.randint(0, int(clicks * 0.3))
    revenue = round(conversions * random.uniform(50, 500), 2)
    roi = round(((revenue - spend) / spend * 100) if spend > 0 else 0, 2)
    
    data.append([
        f"AD_{i+1:04d}",
        random.choice(keywords),
        budget,
        cpc,
        clicks,
        conversions,
        revenue,
        spend,
        roi
    ])
with open('/Users/SATHISH/adroi-app/backend/data/ad_history.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(data)
print("Generated ad_history.csv with 100 rows")
