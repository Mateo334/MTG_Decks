import requests
from bs4 import BeautifulSoup
import re 
import os
import pagination
def download_deck(deck_url):
    """Returns the link to the .txt file"""
    try:
        base_url = 'https://www.mtgtop8.com/'
        response = requests.get(deck_url)
        if response.status_code != 200:
            return None
        soup = BeautifulSoup(response.text, 'html.parser')
        all_links = soup.find_all('a')
        links = [link['href'] for link in all_links if 'href' in link.attrs]
        links = [link for link in links if 'mtgo?d' in link]
        link = base_url+links[0]
        
        response = requests.get(link)
        
        f_value = re.search(r'f=([^&]*)', link).group(1)
        print("Downloading", f_value)
        save_path = f"{f_value}.txt"  # Specify the path where you want to save the file
        save_path = os.path.join("decklists", f"{f_value}.txt")
        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                f.write(response.content)
    except Exception as e:
        return 0

deck_urls = []
l = ['https://www.mtgtop8.com/event?e=66858&f=ST', 'https://www.mtgtop8.com/event?e=66823&f=ST', 
     'https://www.mtgtop8.com/event?e=66807&f=ST', 'https://www.mtgtop8.com/event?e=66747&f=ST',
     'https://www.mtgtop8.com/event?e=66462&f=ST','https://www.mtgtop8.com/event?e=66393&f=ST']
# Tournaments to scrape:
for u in l:
    deck_urls = pagination.get_deck_urls_from_event(u)
    for deck in deck_urls:
        download_deck(deck)



