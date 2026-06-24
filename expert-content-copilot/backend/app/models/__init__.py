from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Enum, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from app.core.database import Base


class PostStatus(enum.Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class Platform(enum.Enum):
    TELEGRAM = "telegram"
    VKONTAKTE = "vkontakte"
    CUSTOM = "custom"


class IdeaStatus(enum.Enum):
    IDEA = "idea"
    IN_WORK = "in_work"
    PUBLISHED = "published"


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    posts = relationship("Post", back_populates="author")
    ideas = relationship("ContentIdea", back_populates="author")


class ContentIdea(Base):
    __tablename__ = "content_ideas"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    status = Column(Enum(IdeaStatus), default=IdeaStatus.IDEA)
    category = Column(String)
    tags = Column(String)  # Comma-separated tags
    author_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    author = relationship("User", back_populates="ideas")
    posts = relationship("Post", back_populates="idea")


class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    status = Column(Enum(PostStatus), default=PostStatus.DRAFT)
    platform = Column(Enum(Platform), default=Platform.TELEGRAM)
    scheduled_at = Column(DateTime(timezone=True))
    published_at = Column(DateTime(timezone=True))
    external_id = Column(String)  # ID in external platform
    author_id = Column(Integer, ForeignKey("users.id"))
    idea_id = Column(Integer, ForeignKey("content_ideas.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    author = relationship("User", back_populates="posts")
    idea = relationship("ContentIdea", back_populates="posts")
    analytics = relationship("PostAnalytics", back_populates="post", uselist=False)


class PostAnalytics(Base):
    __tablename__ = "post_analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), unique=True)
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    reach = Column(Integer, default=0)
    engagement_rate = Column(Float, default=0.0)
    last_updated = Column(DateTime(timezone=True), server_default=func.now())
    
    post = relationship("Post", back_populates="analytics")


class ContentTopic(Base):
    """Topics for 3D graph visualization"""
    __tablename__ = "content_topics"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String)
    color = Column(String, default="#3498db")
    parent_id = Column(Integer, ForeignKey("content_topics.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    children = relationship("ContentTopic", backref="parent", remote_side=[id])
