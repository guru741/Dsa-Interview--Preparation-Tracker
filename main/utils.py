import requests
import json

def get_related_questions(slug):
    url = "https://leetcode.com/graphql"
    headers = {
        "Content-Type": "application/json",
        "Referer": f"https://leetcode.com/problems/{slug}/",
        "User-Agent": "Mozilla/5.0"
    }

    query = """
    query getQuestionDetail($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        similarQuestions
      }
    }
    """

    variables = {"titleSlug": slug}

    try:
        response = requests.post(url, json={"query": query, "variables": variables}, headers=headers)
        response.raise_for_status()
        data = response.json()
        similar = data["data"]["question"]["similarQuestions"]
        return json.loads(similar)
    except Exception as e:
        print("Error fetching related questions:", e)
        return []



def fetch_leetcode_daily_question():
    url = "https://leetcode.com/graphql"
    query = """
    query questionOfToday {
      activeDailyCodingChallengeQuestion {
        date
        link
        question {
          title
          titleSlug
        }
      }
    }
    """
    headers = {
        "Content-Type": "application/json",
        "Referer": "https://leetcode.com/problemset/all/",
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.post(url, json={"query": query}, headers=headers)
        response.raise_for_status()
        data = response.json()

        question_data = data["data"]["activeDailyCodingChallengeQuestion"]["question"]
        return {
            "title": question_data["title"],
            "slug": question_data["titleSlug"]
        }
    except Exception as e:
        print("Error fetching LeetCode question:", e)
        return {
            "title": "Daily Question Not Available",
            "slug": "problems"
        }


# main/utils.py

def get_topic_progress_data():
    topics = [
        {"name": "Binary Tree", "solved": 27, "total": 177},
        {"name": "Graphs", "solved": 12, "total": 55},
        {"name": "Dynamic Programming", "solved": 49, "total": 132},
        # Add more topics as needed
    ]

    questions_by_topic = {
        "Binary Tree": ["Invert Binary Tree", "LCA", "Diameter of Tree"],
        "Graphs": ["BFS", "DFS", "Topological Sort"],
        "Dynamic Programming": ["0/1 Knapsack", "LIS", "Egg Dropping"],
    }

    return topics, questions_by_topic
