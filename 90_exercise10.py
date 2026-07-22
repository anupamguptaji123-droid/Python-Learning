# +++++++++++++++ NewsAPI +++++++++++++++++++++++

# Use the NewsAPI and the requests module to fetch the daily news related to different topics.

# do to : https://newsapi.org/ and explore the various options to build you application

import os
import requests
from dotenv import load_dotenv
import json

# Load .env file
load_dotenv()

# Get API key from .env
api_key = os.getenv("NEWS_API_KEY")

query = input("What type of news are you interested in? ")

url = f"https://newsapi.org/v2/everything?q={query}&apiKey={api_key}"

r = requests.get(url)

news = json.loads(r.text)
# print(news, type(news))
# print(r.json())
# print(r.text)

for article in news["articles"]:
  print(article["title"])
  print(article["description"])
  print("-----------------------------------------------")