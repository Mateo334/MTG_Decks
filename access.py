import requests


def return_cost(card_name):
    """Returns the card cost in USD. Fuck foils."""
    url = f"https://api.scryfall.com/cards/named?exact={card_name}"
    response = requests.get(url)
    if response.status_code == 200 and response.text.strip():
        try:
            data = response.json()
            price_usd = data.get('prices', {}).get('usd', 'N/A')  # 'N/A' if no price exists
            # print(f"Card Name: {data['name']}")
            # print(f"Set Name: {data['set_name']}")
            # print(f"Price (USD): {price_usd}")
            if(not price_usd):
                return 0
            return price_usd

        except ValueError as e:
            print(f"Error decoding JSON: {e}")
            return 0
    else:
        print(f"Error: Unable to fetch data or empty response.")
        return 0
