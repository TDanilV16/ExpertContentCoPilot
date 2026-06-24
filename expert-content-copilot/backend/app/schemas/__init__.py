from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class PostStatusEnum(str, Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class PlatformEnum(str, Enum):
    TELEGRAM = "telegram"
    VKONTAKTE = "vkontakte"
    CUSTOM = "custom"


class IdeaStatusEnum(str, Enum):
    IDEA = "idea"
    IN_WORK = "in_work"
    PUBLISHED = "published"


# === User Schemas ===
class UserBase(BaseModel):
    email: str = Field(..., example="user@example.com")
    full_name: Optional[str] = Field(None, example="John Doe")


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# === Content Idea Schemas ===
class ContentIdeaBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[str] = None


class ContentIdeaCreate(ContentIdeaBase):
    pass


class ContentIdeaUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[IdeaStatusEnum] = None
    category: Optional[str] = None
    tags: Optional[str] = None


class ContentIdeaResponse(ContentIdeaBase):
    id: int
    status: IdeaStatusEnum
    author_id: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True


# === Post Schemas ===
class PostBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    platform: PlatformEnum = PlatformEnum.TELEGRAM
    scheduled_at: Optional[datetime] = None


class PostCreate(PostBase):
    idea_id: Optional[int] = None


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    status: Optional[PostStatusEnum] = None
    platform: Optional[PlatformEnum] = None
    scheduled_at: Optional[datetime] = None


class PostAnalyticsResponse(BaseModel):
    id: int
    post_id: int
    views: int = 0
    likes: int = 0
    comments: int = 0
    shares: int = 0
    reach: int = 0
    engagement_rate: float = 0.0
    
    class Config:
        from_attributes = True


class PostResponse(PostBase):
    id: int
    status: PostStatusEnum
    published_at: Optional[datetime]
    author_id: Optional[int]
    idea_id: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]
    analytics: Optional[PostAnalyticsResponse] = None
    
    class Config:
        from_attributes = True


# === Topic Schemas ===
class ContentTopicBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    category: Optional[str] = None
    color: str = "#3498db"


class ContentTopicCreate(ContentTopicBase):
    parent_id: Optional[int] = None


class ContentTopicResponse(ContentTopicBase):
    id: int
    parent_id: Optional[int]
    children: List["ContentTopicResponse"] = []
    created_at: datetime
    
    class Config:
        from_attributes = True


# === AI Analysis Schemas ===
class TextAnalysisRequest(BaseModel):
    text: str = Field(..., min_length=10)


class TextAnalysisResponse(BaseModel):
    grammar_issues: List[str] = []
    style_suggestions: List[str] = []
    title_variants: List[str] = []
    readability_score: float = 0.0
    sentiment: str = "neutral"
    seo_keywords: List[str] = []


class AICompletionRequest(BaseModel):
    prompt: str
    context: Optional[str] = None
    max_tokens: int = 500


class AICompletionResponse(BaseModel):
    text: str
    model: str


# === Analytics Schemas ===
class PlatformMetrics(BaseModel):
    platform: str
    total_posts: int
    avg_views: float
    avg_likes: float
    avg_comments: float


class DashboardAnalytics(BaseModel):
    total_posts: int
    total_views: int
    total_likes: int
    top_posts: List[PostResponse] = []
    platform_metrics: List[PlatformMetrics] = []


# === Auth Schemas ===
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: Optional[str] = None
