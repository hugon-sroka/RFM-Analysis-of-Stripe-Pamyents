import stripe
import pandas as pd
from faker import Faker
import random
import config

fake = Faker()

def create_cardholder():
    holder = stripe.issuing.Cardholder.create(
        type="individual",
        name=fake.name(),
        email=fake.email(),
        phone_number=fake.phone_number(),
        billing={"address": {
            "line1": fake.street_address(),
            "city": fake.city(),
            "state": fake.state_abbr(),
            "postal_code": fake.postcode(),
            "country": "US"
        }}
    )
    return holder

if __name__ == "__main__":
    h = create_cardholder()
    print(h.id, h.name)
