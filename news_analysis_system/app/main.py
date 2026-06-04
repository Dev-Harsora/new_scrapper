from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import requests
from bs4 import BeautifulSoup

from app.database import get_db
from app.models import Article
from app.sentiment import get_sentiment
from app.categorizer import categorize_news
from app.text_processor import clean_text

app = FastAPI(
    title="News Analysis API"
)


@app.get("/")
def root():
    return {
        "message": "News Analysis API is running"
    }


@app.get("/test")
def test():
    return {
        "status": "working"
    }


@app.post("/scrape")
def scrape_news(db: Session = Depends(get_db)):

    url = "https://news.ycombinator.com"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    titles = soup.find_all("span", class_="titleline")

    saved_articles = []

    for title in titles[:10]:

        headline = title.get_text()

        clean_headline = clean_text(headline)

        sentiment = get_sentiment(clean_headline)

        category = categorize_news(clean_headline)

        article = Article(
            title=clean_headline,
            content=clean_headline,
            publish_date="Unknown",
            sentiment=sentiment,
            category=category
        )

        db.add(article)

        saved_articles.append({
            "title": clean_headline,
            "sentiment": sentiment,
            "category": category
        })

    db.commit()

    return {
        "message": f"{len(saved_articles)} articles saved",
        "articles": saved_articles
    }


@app.get("/articles")
def get_articles(db: Session = Depends(get_db)):

    articles = db.query(Article).all()

    return [
        {
            "id": article.id,
            "title": article.title,
            "content": article.content,
            "publish_date": article.publish_date,
            "sentiment": article.sentiment,
            "category": article.category
        }
        for article in articles
    ]