import pandas as pd
import random
from faker import Faker

fake = Faker()

def generate_transactions(card, n = 1000):
    merchant_categories = ["grocery", "electronics", "restaurant",
                           "travel", "fuel", "clothing", "sport", "medicines"]
    regions = ["US"]
    data = []

    for _ in range(n):
        card_id = random.choice(cards)
        amount = random.randint(100, 20000)
        currency = "usd"
        merchant = fake.company()
        category = random.choice(merchant_categories)
        country = random.choice(regions)
        t_type = random.choice(["purchase", "refund"])
        data.append({
            "card_id": card_id,
            "amount": amount / 100,
            "currency": currency,
            "type": t_type,
            "merchant": merchant,
            "category": category,
            "country": country,
            "created": fake.date_time_this_year(),
        })

    return pd.DataFrame(data)
