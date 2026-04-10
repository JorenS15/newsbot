import json
import os

# This script is to save the url of the article so that you don't get the same article over and over every time newsbot runs.

DATA_FILE = "data/seen.json"


def load_seen():
    if not os.path.exists(DATA_FILE):
        return set()

    try:
        with open(DATA_FILE, "r") as f:
            return set(json.load(f))
    except json.JSONDecodeError:
        return set()


def save_seen(seen_links):
    with open(DATA_FILE, "w") as f:
        json.dump(list(seen_links), f)


def filter_new_articles(articles):
    seen = load_seen()
    new_articles = []

    for article in articles:
        if article["link"] not in seen:
            new_articles.append(article)
            seen.add(article["link"])

    save_seen(seen)

    return new_articles
