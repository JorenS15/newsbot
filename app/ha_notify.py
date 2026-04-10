import requests

#Fill in your Home Assistant URL and Long-Lived Access Token
HA_URL_USER1 = ""
HA_URL_USER2 = ""
HA_TOKEN = ""

HEADERS = {
    "Authorization": f"Bearer {HA_TOKEN}",
    "Content-Type": "application/json",
}

def send_notifications(title, message, relevant_for):
    relevant_for = relevant_for.lower()
    # Notification to USER1
    if "user1" in relevant_for:
        send_notification_to_ha(HA_URL_USER1, title, message)

    # Notification to USER2
    if "user2" in relevant_for:
        send_notification_to_ha(HA_URL_USER2, title, message)

def send_notification_to_ha(url, title, message):
    data = {"title": title, "message": message}
    response = requests.post(url, json=data, headers=HEADERS)
    if response.status_code != 200:
        print(f"Error with notification: {response.status_code}, {response.text}")
    else:
        print(f"Notification send: {title} -> {url}")
