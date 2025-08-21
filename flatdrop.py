"""
flatdrop.py – Daily AA/Recovery Topic + Reflections Blurb Generator
Version: 0.1.0
Build: 1
"""

import datetime

def get_today():
    return datetime.date.today()

def get_daily_reflections_link():
    today = get_today()
    return "https://www.aa.org/daily-reflections"

def generate_topic_blurb():
    topic = "Step 8 – Willingness to Make Amends"
    focus = "What’s the difference between willingness and readiness? What if I’m still angry?"
    daily_link = get_daily_reflections_link()

    return f"""📅 Today's Topic: {topic}
🧠 Focus: {focus}

📖 Daily Reflections: {daily_link}

🙏 7th Tradition reminder: We are self-supporting through our own contributions.
🚨 Safety Statement: This meeting supports a respectful and inclusive environment.

(Please refrain from crosstalk and mute when not speaking.)"""

if __name__ == "__main__":
    print(generate_topic_blurb())
