import pandas as pd
import os
import access
# Folder Name	Quantity	Trade Quantity	Card Name	Set Code	Set Name
# Card Number	Condition	Printing	Language	Price Bought	Date Bought	LOW	MID	MARKET
cards = pd.read_csv("bloomburrow.csv", sep=",", skiprows=1) #All my cards
cards = cards.iloc[1:]

current_directory = os.getcwd()
folder_path = os.path.join(current_directory, 'decklists')
os.chdir(folder_path)
# print(os.listdir(folder_path))
def evaluate_deck(deck):
    """Accepts a .txt file of cards and returns a list of lists where first el is the count of cards,
    the second is the card name."""
    with open(deck, 'r') as file:
        deck_cards = []
        for line in file:
            if(not line.isspace()):
                if(any(char.isdigit() for char in line)):
                    split_line = line.strip().split()
                    deck_cards.append([int(split_line[0]), " ".join(split_line[1:])])
    return deck_cards

def get_diff_cards(deck_cards):
    """Accepts the list of lists from evaluate_deck and returns the cards it would take
    to create it. Ie. the list of cards I need to buy."""
    for card in deck_cards:
        if(cards['Card Name'].isin([card[-1]]).any()): # I have the card
            if(card[0]>4):
                card[0] = 0
                continue
            if(card[0]< int(cards[cards['Card Name'] == card[-1]]['Quantity'].iloc[0])): # I have more than are in this deck
                card[0] = 0
                continue
            card[0]-= int(cards[cards['Card Name'] == card[-1]]['Quantity'].iloc[0])
    return deck_cards

def get_deck_diff_cost(deck_cards):
    """Accepts the filtered deck and returns the cost and number of cards."""
    cost = 0
    count = 0
    for card in deck_cards:
        count += card[0]
        cost += card[0]*float(access.return_cost(card[-1]))
    return count, cost

# decks_eval = []
for deck in os.listdir():
    if deck.endswith(".txt"):
        if(deck == 'decks_eval.txt'): continue
        deck_cards = evaluate_deck(deck)
        deck_cards = get_diff_cards(deck_cards)
        print(deck[:-4])
        deck_diff_cost = get_deck_diff_cost(deck_cards)
        with open('decks_eval.txt', 'a') as file:
            card = ["Count:", deck_diff_cost[0], "Cost:", float(f"{deck_diff_cost[-1]:.2f}"), deck]
            file.write(str(card) + '\n')
        # decks_eval.append(["Count:", deck_diff_cost[0], "Cost:", float(f"{deck_diff_cost[-1]:.2f}"), deck])


