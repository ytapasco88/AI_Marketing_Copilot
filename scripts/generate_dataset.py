import pandas as pd
import numpy as np
import random
from pathlib import Path

np.random.seed(42)

dates = pd.date_range("2023-01-01", "2024-12-31")

campaigns = [
    "CC_Acquisition",
    "Loan_Leads",
    "Savings_Growth",
    "Mortgage_Q4",
    "Insurance_Promo"
]

products = [
    "credit_card",
    "personal_loan",
    "savings_account",
    "mortgage",
    "insurance"
]

channels = [
    "google_ads",
    "facebook_ads",
    "instagram_ads",
    "programmatic",
    "youtube_ads"
]

rows = []

for date in dates:

    # estacionalidad mensual
    month_factor = 1

    if date.month in [11]:  # black friday
        month_factor = 1.8

    elif date.month in [12]:  # navidad
        month_factor = 1.6

    elif date.month in [6,7]:  # campañas mitad de año
        month_factor = 1.3

    for campaign in campaigns:

        channel = random.choice(channels)
        product = random.choice(products)

        base_impressions = np.random.randint(20000, 100000)

        impressions = int(base_impressions * month_factor)

        ctr = np.random.uniform(0.01, 0.05)
        clicks = int(impressions * ctr)

        cpc = np.random.uniform(0.3, 1.8)
        spend = clicks * cpc

        conversion_rate = np.random.uniform(0.03, 0.12)
        conversions = int(clicks * conversion_rate)

        revenue_per_conversion = np.random.uniform(80, 500)
        revenue = conversions * revenue_per_conversion

        rows.append([
            date,
            campaign,
            product,
            channel,
            impressions,
            clicks,
            round(spend,2),
            conversions,
            round(revenue,2)
        ])

df = pd.DataFrame(rows, columns=[
    "date",
    "campaign_name",
    "product",
    "channel",
    "impressions",
    "clicks",
    "spend",
    "conversions",
    "revenue"
])

output_path = Path("data/raw")
output_path.mkdir(parents=True, exist_ok=True)

file_path = output_path / "paid_media_dataset.csv"

df.to_csv(file_path, index=False)

print("Dataset generado correctamente")
print(file_path)
print(df.head())