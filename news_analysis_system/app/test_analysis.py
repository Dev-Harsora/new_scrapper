# app/test_analysis.py

from app.sentiment import get_sentiment
from app.categorizer import categorize_news
from app.text_processor import clean_text

headline = "AI startup raises $50 million!"

headline = clean_text(headline)

print("Headline:", headline)
print("Sentiment:", get_sentiment(headline))
print("Category:", categorize_news(headline))
