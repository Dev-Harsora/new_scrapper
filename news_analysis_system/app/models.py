from sqlalchemy import Column, Integer, String, Text
from app.database import Base


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500))
    content = Column(Text)
    publish_date = Column(String(100))
    sentiment = Column(String(50))
    category = Column(String(50))