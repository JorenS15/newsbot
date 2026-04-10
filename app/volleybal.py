import requests
import json
from pathlib import Path

# This file is for receiving scores and saving already sent volleybal scores so that you don't get the same score over and over again.

# Put the URL of your livescore website under URL. (the current URL is for the Belgian livescore site)
SENT_FILE = Path("data/sent_volleyball.json")
URL = "https://livescore.volleyadmin2.be/update"

# competitions that you want to follow (this is an example of Belgian series)
ALLOWED_SERIES = [
    "BeNeConference",
    "Challenge Play Off Heren",
    "LIGA Heren"
]

# teams that you want to follow (this is an example of the national team of Belgium)
ALLOWED_TEAMS = [
    "Belgium",
    "Red Dragons",
    "Yellow Tigers"
]


def load_sent():
    if not SENT_FILE.exists():
        return []
    with open(SENT_FILE) as f:
        return json.load(f)


def save_sent(sent):
    SENT_FILE.parent.mkdir(exist_ok=True)
    with open(SENT_FILE, "w") as f:
        json.dump(sent, f)


def is_allowed_competition(serie):
    for s in ALLOWED_SERIES:
        if s.lower() in serie.lower():
            return True
    return False


def is_allowed_team(home, away):
    for t in ALLOWED_TEAMS:
        if t.lower() in home.lower() or t.lower() in away.lower():
            return True
    return False

def is_match_finished(match):
    """
    match: dict met oa "match_score": "3 - 0"
    """
    score = match.get("match_score", "")
    try:
        team1_sets, team2_sets = map(int, score.split("-"))
        return team1_sets == 3 or team2_sets == 3
    except:
        return False

def get_new_results():

    sent = load_sent()

    r = requests.get(URL)
    data = r.json()

    new_messages = []

    for match in data:

        matchid = match["matchid"]
        serie = match["seriename"]
        home = match["home"]
        away = match["visitors"]
        score = match["match_score"]

        if score == "":
            continue

        if matchid in sent:
            continue

        # FILTER
        if not (is_allowed_competition(serie) or is_allowed_team(home, away)):
            continue

        sets = match["match_sets"]

        message = f"🏐 {home} {score} {away}\n{serie}\nSets: {sets}"

        new_messages.append(message)
        sent.append(matchid)

    save_sent(sent)

    return new_messages
