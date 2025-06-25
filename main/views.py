import datetime
import json
import requests
from bs4 import BeautifulSoup
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.utils.text import slugify
from django.views.decorators.csrf import csrf_exempt
from .utils import get_topic_progress_data

from .models import DSAQuestion, CodeSubmission
from .utils import (
    fetch_leetcode_daily_question,
    get_topic_progress_data
)
from .data import topic_questions, dsa_topics
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import logout as django_logout


# ================== Registration Form ==================


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text="Required")

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']



# ================== register ==================

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserRegisterForm()
    
    return render(request, 'main/register.html', {'form': form})


# ================== login ==================
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    django_logout(request) 
    return redirect('home')
# ================== login ==================


def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('home')  # or 'dashboard'
    else:
        form = AuthenticationForm()

    return render(request, 'main/login.html', {'form': form})


# ================== Daily Quote ==================
QUOTES = [
    "Consistency is more important than intensity.",
    "Strive for progress, not perfection.",
    "DSA mastery takes time. Keep going.",
    "Debugging is twice as hard as writing the code in the first place.",
    "The best way to learn is by doing.",
    "Don't practice until you get it right. Practice until you can't get it wrong.",
    "Every expert was once a beginner. Keep pushing.",
    "Success in coding comes from solving one problem at a time.",
    "You don’t learn to walk by following rules. You learn by doing and falling.",
    "Code. Fail. Debug. Repeat. That’s how mastery is built.",
]

def get_daily_quote():
    today = datetime.date.today()
    return QUOTES[today.toordinal() % len(QUOTES)]

# ================== Home ==================
def home(request):
    quote = get_daily_quote()

    try:
        daily_question_data = fetch_leetcode_daily_question()
        slug = daily_question_data["slug"]
    except Exception:
        daily_question_data = {"title": "Two Sum", "slug": "two-sum"}
        slug = "two-sum"

    question = DSAQuestion.objects.filter(slug=slug).first()
    if not question:
        question = DSAQuestion.objects.create(
            title=daily_question_data["title"],
            slug=slug,
            description="Auto-fetched from LeetCode",
            difficulty="Unknown",
            platform="leetcode"
        )

    topics_data, _ = get_topic_progress_data()

    # Flatten all questions
    all_questions = []
    for q_list in topic_questions.values():
        all_questions.extend(q_list)

    return render(request, 'main/home.html', {
        "quote": quote,
        "daily_question": question,
        "topics": topics_data,
        "questions": all_questions,
    })

# ================== Profile ==================
def profile(request):
    return render(request, 'main/profile.html')

# ================== Practice ==================
@login_required
def practice(request):
    return render(request, 'main/practice.html', {"quote": get_daily_quote()})

# ================== Leaderboard ==================
@login_required
def leaderboard(request):
    leaderboard_data = [
        {"rank": 1, "name": "Aryan Patel", "problems": 145, "points": 3210},
        {"rank": 2, "name": "Priya Sharma", "problems": 132, "points": 3102},
        {"rank": 3, "name": "Rohan Mehta", "problems": 127, "points": 3012},
        {"rank": 4, "name": "Sonal Raj", "problems": 115, "points": 2954},
        {"rank": 5, "name": "Kumar Swami", "problems": 110, "points": 2912},
    ]

    return render(request, "main/leaderboard.html", {
        "leaderboard": leaderboard_data,
        "quote": get_daily_quote()
    })


# ================== Dashboard ==================
@login_required
def dashboard(request):
    topics_data, questions_by_topic = get_topic_progress_data()

    total_solved = sum(topic["solved"] for topic in topics_data)
    total_theory_topics = sum(1 for topic in questions_by_topic if topic.lower().startswith("theory"))

    solved_theory_questions = []
    for topic, questions in questions_by_topic.items():
        if topic.lower().startswith("theory"):
            solved_theory_questions.extend(questions)

    badges = [
        {'name': 'Beginner 50 Problems', 'image_url': '/static/main/badges/beginner.png'},
        {'name': 'Streak Master 30-Days', 'image_url': '/static/main/badges/streak.png'},
        {'name': 'Top Performer', 'image_url': '/static/main/badges/top.png'},
    ]

    context = {
        'user': request.user,
        'total_solved': total_solved,
        'total_theory_topics': total_theory_topics,
        'current_streak': 12,
        'badge_count': len(badges),
        'ranking': 5,
        'badges': badges,
        'solved_theory_questions': solved_theory_questions
    }

    return render(request, 'main/dashboard.html', context)


# ================== Progress ==================
@login_required
def progress(request):
    topics, questions_by_topic = get_topic_progress_data()
    return render(request, 'main/progress.html', {
        "topics": topics,
        "questions_by_topic": questions_by_topic,
    })

# ================== Topics & Detail ==================
@login_required
def topics(request):
    return render(request, 'main/topics.html', {'dsa_topics': dsa_topics})

@login_required
def topic_detail(request, topic_name):
    questions = topic_questions.get(topic_name, [])
    return render(request, 'main/topic_detail.html', {
        'topic': topic_name,
        'questions': questions,
    })




# ================== Get LeetCode Description ==================

def get_leetcode_description(slug):
    url = "https://leetcode.com/graphql"
    query = """
    query getQuestionDetail($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        content
      }
    }
    """
    headers = {
        "Content-Type": "application/json",
        "Referer": f"https://leetcode.com/problems/{slug}/",
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.post(url, json={"query": query, "variables": {"titleSlug": slug}}, headers=headers)
        response.raise_for_status()
        data = response.json()
        content = data.get("data", {}).get("question", {}).get("content")

        if content:
            return content, "leetcode"
        else:
            return get_gfg_description(slug)
    except Exception:
        return get_gfg_description(slug)


# ================== Get GFG Description ==================

def get_gfg_description(slug):
    try:
        search_query = slug.replace("-", " ")
        search_url = f"https://www.geeksforgeeks.org/?s={search_query}"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(search_url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        article_link = soup.select_one("div.header-title > a")

        if not article_link:
            return "<p><strong>No matching GFG article found.</strong></p>", "gfg"

        article_url = article_link["href"]
        article_response = requests.get(article_url, headers=headers)
        article_soup = BeautifulSoup(article_response.text, "html.parser")
        content_div = article_soup.find("div", class_="entry-content")

        return (str(content_div) if content_div else "<p><strong>GFG article content not found.</strong></p>"), "gfg"
    except Exception as e:
        return f"<p><strong>Error fetching GFG description:</strong> {e}</p>", "gfg"


# ================== Get Related Questions (LeetCode GraphQL) ==================

def get_related_questions(slug):
    query = """
    query getQuestionDetail($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        similarQuestions
      }
    }
    """
    headers = {
        "Content-Type": "application/json",
        "Referer": f"https://leetcode.com/problems/{slug}/",
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.post("https://leetcode.com/graphql", json={"query": query, "variables": {"titleSlug": slug}}, headers=headers)
        response.raise_for_status()
        similar = response.json()["data"]["question"]["similarQuestions"]
        return json.loads(similar)
    except Exception as e:
        print("Error fetching related questions:", e)
        return []


# ================== Code Editor View ==================

def code_editor(request, slug):
    question = DSAQuestion.objects.filter(slug=slug).first()

    if not question:
        desc, source = get_leetcode_description(slug)
        title = slug.replace("-", " ").title()

        question = DSAQuestion.objects.create(
            title=title,
            slug=slug,
            description=desc,
            difficulty="Unknown",
            platform=source  # 'leetcode' or 'gfg'
        )

    related_questions = get_related_questions(slug)

    return render(request, 'main/code_editor.html', {
        "title": question.title,
        "description": question.description,
        "related_questions": related_questions,
    })

# ================== Code Editor ==================

def code_editor(request, slug):
    question = DSAQuestion.objects.filter(slug=slug).first()
    if not question:
        desc = get_leetcode_description(slug)
        title = slug.replace("-", " ").title()
        question = DSAQuestion.objects.create(
            title=title,
            slug=slug,
            description=desc,
            difficulty="Unknown",
            platform="leetcode"
        )

    related_questions = get_related_questions(slug)

    return render(request, 'main/code_editor.html', {
        "title": question.title,
        "description": question.description,
        "related_questions": related_questions,
    })

# ================== Save Code ==================

@csrf_exempt
def save_code(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        title = data.get('title')
        language = data.get('language')
        code = data.get('code')

        submission = CodeSubmission.objects.create(
            title=title,
            language=language,
            code=code
        )
        return JsonResponse({'status': 'success', 'id': submission.id})
    return JsonResponse({'status': 'error'}, status=400)

# ================== API: Get All Related ==================

def get_all_related(request):
    title = request.GET.get("title")
    if not title:
        return JsonResponse({"questions": []})

    slug = slugify(title)
    related = get_related_questions(slug)
    return JsonResponse({"questions": related})

# ================== crash course ==================
@login_required
def crash_course(request, days):
    all_questions = []
    for topic, questions in topic_questions.items():
        for title in questions:
            all_questions.append({
                "title": title,
                "slug": slugify(title)
            })

    top_questions = all_questions[:days]  # Top N questions

    return render(request, "main/crash_course.html", {
        "days": days,
        "questions": top_questions
    })