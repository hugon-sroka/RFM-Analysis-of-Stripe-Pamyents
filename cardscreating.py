import stripe
import config

def create_card(holder_id: str):
    card = stripe.issuing.Card.create(
        cardholder=holder_id,
        currency="usd",
        type="virutal"
    )
    return card

