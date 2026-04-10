import feedparser

# Add the url's of all the RSS feeds you want here
FEEDS = [
    "https://url1",
    "https://url2",
]

def fetch_articles():
    articles = []

    for url in FEEDS:
        feed = feedparser.parse(url)

        for entry in feed.entries:
            articles.append({
                "title": entry.get("title"),
                "link": entry.get("link"),
                "summary": entry.get("summary", ""),
                "published": entry.get("published", ""),
                "source": feed.feed.get("title", "Unknown")
            })

    return articles
