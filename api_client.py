import pandas as pd
import random
from faker import Faker

def get_transactions_from_api():
    raise NotImplementedError("No access to API in this environment, try to use mock")

def get_mock_transactions(n=1000):
    #generator of synthetic data regarding to API documentation
    fake = Faker()
    data = []

    for _ in range(n):
        data.append({
            "card_id": fake.uuid4(),
            "transaction_id": fake.uuid4(),
            "amount": random.randint(1,2000)
            "currency": "usd",
            "type": random.choice(["purchase", "refund"]),
            "merchant_type": random_choice(["grocery", "travel", "fuel"]),
            "country": random.choice(["US", "FR", "DE"]),
            "created": fake_date_time_this_year()
        })
    return pd.DataFrame(data)
