from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models import Post, PostStatus, Platform, PostAnalytics
from app.schemas import PostCreate, PostUpdate, PostResponse, PostStatusEnum
from app.services.ai_service import ai_service

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("/", response_model=List[PostResponse])
async def get_posts(
    skip: int = 0,
    limit: int = 20,
    status: PostStatusEnum = None,
    platform: Platform = None,
    db: AsyncSession = Depends(get_db)
):
    """Get all posts with optional filtering"""
    query = select(Post)
    
    if status:
        query = query.where(Post.status == PostStatus(status.value))
    if platform:
        query = query.where(Post.platform == platform)
    
    query = query.offset(skip).limit(limit).order_by(Post.created_at.desc())
    
    result = await db.execute(query)
    posts = result.scalars().all()
    
    return posts


@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: int, db: AsyncSession = Depends(get_db)):
    """Get a specific post by ID"""
    result = await db.execute(
        select(Post).where(Post.id == post_id)
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return post


@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(
    post_data: PostCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new post"""
    post = Post(
        title=post_data.title,
        content=post_data.content,
        platform=post_data.platform,
        scheduled_at=post_data.scheduled_at,
        idea_id=post_data.idea_id,
        status=PostStatus.DRAFT
    )
    
    db.add(post)
    await db.flush()
    await db.refresh(post)
    
    # Create empty analytics record
    analytics = PostAnalytics(post_id=post.id)
    db.add(analytics)
    await db.flush()
    
    return post


@router.put("/{post_id}", response_model=PostResponse)
async def update_post(
    post_id: int,
    post_data: PostUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a post"""
    result = await db.execute(
        select(Post).where(Post.id == post_id)
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    update_data = post_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)
    
    await db.flush()
    await db.refresh(post)
    
    return post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a post"""
    result = await db.execute(
        select(Post).where(Post.id == post_id)
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    await db.delete(post)
    await db.flush()


@router.post("/{post_id}/publish", response_model=PostResponse)
async def publish_post(post_id: int, db: AsyncSession = Depends(get_db)):
    """Publish a post immediately"""
    result = await db.execute(
        select(Post).where(Post.id == post_id)
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post.status = PostStatus.PUBLISHED
    from datetime import datetime
    post.published_at = datetime.utcnow()
    
    await db.flush()
    await db.refresh(post)
    
    return post


@router.post("/{post_id}/analyze")
async def analyze_post_content(post_id: int, db: AsyncSession = Depends(get_db)):
    """Analyze post content using AI"""
    result = await db.execute(
        select(Post).where(Post.id == post_id)
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    analysis = await ai_service.analyze_text(post.content)
    return analysis
