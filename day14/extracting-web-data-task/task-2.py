import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url) 
soup = BeautifulSoup(response.text, "html.parser")

# Extract title
title = soup.title.text 
print("Title:", title)

# Extract link
link = soup.find("a")
print("Link:", link["href"])