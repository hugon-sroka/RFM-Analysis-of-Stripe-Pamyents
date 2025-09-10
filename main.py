from cardholderscreate import create_cardholder
from cardscreating import create_card
from transactiongenerator import generate_transactions

def main():
    holders = [create_cardholder() for _ in range(10)]
    cards = [create_card(h.id) for h in holders]
    
    df = generate_transactions([c.id for c in cards], n=200)
    print(df.head())

if __name__ == "__main__":
    main()