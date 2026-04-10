from rss import fetch_articles
from storage import filter_new_articles
from llm import score_article
from ha_notify import send_notifications
from volleybal import get_new_results

MIN_SCORE = 7  # minimum score to send a notification

def main():
    # First volleybal check
    volley_messages = get_new_results()
    for msg in volley_messages:
        print(f"🏐 Volleybal score: {msg}")
        send_notifications(
            "🏐 Volleybal score",
            msg,
            "USER1,USER2"
        )

    # Then check RSS article
    articles = fetch_articles()
    new_articles = filter_new_articles(articles)

    if not new_articles:
        print("No new articles")
        return

    for article in new_articles:
        title = article["title"]
        summary = article["summary"]
        source = article["source"]

        # AI scoring
        score_USER1, reason_USER1, score_USER2, reason_USER2, relevant_for = score_article(
            title,
            summary,
            source
        )

	# Add scores for logging
        article["score_USER1"] = score_USER1
        article["reason_USER1"] = reason_USER1
        article["score_USER2"] = score_USER2
        article["reason_USER2"] = reason_USER2

        # Print overview in terminal
        print(
            f"{title} ({source}) "
            f"→ USER1: {score_USER1}/10 | USER2: {score_USER2}/10"
        )
        print(f"  reden USER1: {reason_USER1}")
        print(f"  reden USER2: {reason_USER2}")

        # Determine who receives notification
        notif_relevant_for = []
        relevant_for_lower = relevant_for.lower()

        if score_USER1 >= MIN_SCORE and "USER1" in relevant_for_lower:
            notif_relevant_for.append("USER1")

        if score_USER2 >= MIN_SCORE and "USER2" in relevant_for_lower:
            notif_relevant_for.append("USER2")

        # Sending notification
        if notif_relevant_for:
            send_notifications(
                f"NewsBot: {title}",
                summary,
                ",".join(notif_relevant_for)
            )
            print(f"(Notification send) {title} -> {notif_relevant_for}")

    # Overview
    print("\nOverview of new articles")
    for article in new_articles:
        print(f"- {article['title']} ({article['source']})")


if __name__ == "__main__":
    main()
