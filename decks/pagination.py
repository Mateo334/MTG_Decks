import requests
from bs4 import BeautifulSoup
import re

   
def insert_between_regex(input_string, insert_string, char1, char2):
    pattern = f"({re.escape(char1)}.*?{re.escape(char2)})"
    result = re.sub(pattern, lambda match: match.group(1)[:match.group(1).rfind(char2)] + insert_string + char2, input_string)
    return result


def get_deck_urls_from_event(event_url):
    """Returns a list of links to the decks from a given event in mtgtop8 site."""
    
    response = requests.get(event_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Deck pages are identified by 'd=' in their href
    deck_links = soup.find_all('a', href=lambda href: href and 'd=' in href)

    # Full URLs extraction
    deck_urls = [f"https://www.mtgtop8.com{link['href']}" for link in deck_links]
    deck_urls = [insert_between_regex(link, "/event", '/', '?') for link in deck_urls]
    return deck_urls
