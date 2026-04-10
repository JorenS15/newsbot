import requests
import json

# Fill in your Ollama URL and the model you want to use
OLLAMA_URL = ""
MODEL = ""

def score_article(title, summary, source):
# The system prompt contains all the rules for the LLM. Make sure it is a strict prompt to ensure it doesn't hallucinate. This is an example format of the system prompt
    system_prompt ="""
You are a strict news-filtering bot. You assess whether an article is relevant for USER1 or USER2

INTERESTS USER1:
interest 1, interest 2/another name for interest 2, interest 3, ...

INTERESTS USER2:
interest 1, interst 2, interest 3, ...

STRICT RULES:
1. (very important) NEVER give for example "seven" as a score, always give a number.
2. rule 2
3. rule 3

OUTPUT FORMAAT:
Summary: <max 178 karakters>
Score USER1: <number 1-10>
Reason USER1: <max 2 sentences, cite the interest>
Score USER2: <number>
Reden USER2: <max 2 sentences, cite the interest>
Relevant for: <USER1, USER2 or none>
"""

    # The user prompt contains the article itself
    user_prompt = f"Rate this article:\nTitle: {title}\nSummary: {summary}\nSource: {source}"

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "stream": False,
        "options": {
            "temperature": 0,
            "top_p": 0.1,
            "num_predict": 400
        }
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        result = response.json().get("message", {}).get("content", "")
        
        lines = [l.strip() for l in result.split("\n") if l.strip()]
        
        score_USER1 = 0
        score_USER2 = 0
        reason_USER1 = "No match found"
        reason_USER2 = "No match found"
        relevant_for = "none"

        for line in lines:
            if "score USER1" in line.lower():
                try: score_USER1 = int(''.join(filter(str.isdigit, line)))
                except: pass
            elif "reden USER1" in line.lower():
                reason_USER1 = line.split(":", 1)[1].strip() if ":" in line else line
            elif "score USER2" in line.lower():
                try: score_USER2 = int(''.join(filter(str.isdigit, line)))
                except: pass
            elif "reden USER2" in line.lower():
                reason_USER2 = line.split(":", 1)[1].strip() if ":" in line else line
            elif "relevant for" in line.lower():
                relevant_for = line.split(":", 1)[1].strip() if ":" in line else line

        return score_USER1, reason_USER1, score_USER2, reason_USER2, relevant_for

    except Exception as e:
        print(f"Error by calling Ollama: {e}")
        return 0, str(e), 0, str(e), "Error"
