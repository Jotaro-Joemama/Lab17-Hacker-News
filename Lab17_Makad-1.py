
"""
Program: Lab 17 - Hacker News Articles
Author: Makaden Eveland
Purpose: Retrieve popular articles from Hacker News
         and display their titles and comment counts.
Starter Code: Based on the Hacker News API example
              from Python Crash Course, Chapter 17.
Date: 2026-12-12
"""

import requests

# Get the IDs of the most popular Hacker News articles.
url = "https://hacker-news.firebaseio.com/v0/topstories.json"
response = requests.get(url)
print(f"Status code: {response.status_code}")

# Convert the response into a Python list.
submission_ids = response.json()

# Store article information.
submission_dicts = []

# Retrieve information for the first 30 articles.
for submission_id in submission_ids[:30]:
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    response = requests.get(url)

    # Skip articles that could not be retrieved.
    if response.status_code != 200:
        continue

    response_dict = response.json()

    # Skip missing or invalid article data.
    if not response_dict or 'title' not in response_dict:
        continue

    # Create a dictionary for each article.
    submission_dict = {
        'title': response_dict['title'],
        'comments': response_dict.get('descendants', 0),
    }

    submission_dicts.append(submission_dict)

# Display the articles and their comment counts.
for submission_dict in submission_dicts:
    print(f"\nTitle: {submission_dict['title']}")
    print(f"Comments: {submission_dict['comments']}")
