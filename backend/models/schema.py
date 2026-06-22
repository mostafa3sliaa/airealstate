from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from models.database import Base

class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True) # e.g. facebook, aqarmap
    url = Column(String, unique=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    posts = relationship("Post", back_populates="source")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("sources.id"))
    author_name = Column(String)
    post_text = Column(Text)
    post_url = Column(String, unique=True)
    created_at = Column(DateTime(timezone=True), nullable=True)
    scraped_at = Column(DateTime(timezone=True), server_default=func.now())

    source = relationship("Source", back_populates="posts")
    comments = relationship("Comment", back_populates="post")

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"))
    author_name = Column(String)
    comment_text = Column(Text)
    created_at = Column(DateTime(timezone=True), nullable=True)

    post = relationship("Post", back_populates="comments")

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    source_type = Column(String) # "post" or "comment"
    source_id = Column(Integer) # ID in posts or comments table
    lead_name = Column(String)
    intent = Column(String) # buyer, seller, broker, irrelevant
    property_type = Column(String) # villa, apartment, etc.
    location = Column(String) # Sheikh Zayed, North Coast, etc.
    budget_min = Column(Float, nullable=True)
    budget_max = Column(Float, nullable=True)
    urgency = Column(String) # high, medium, low
    score = Column(Integer) # 0-100
    contact_link = Column(String)
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class SearchKeyword(Base):
    __tablename__ = "search_keywords"

    id = Column(Integer, primary_key=True, index=True)
    keyword = Column(String, unique=True, index=True)
    enabled = Column(Boolean, default=True)
