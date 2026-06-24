from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List

from app.core.database import get_db
from app.models import Post, PostAnalytics, Platform
from app.schemas import TextAnalysisRequest, TextAnalysisResponse, DashboardAnalytics, PlatformMetrics
from app.services.ai_service import ai_service

router = APIRouter(tags=["analytics"])


@router.post("/analyze", response_model=TextAnalysisResponse)
async def analyze_text(request: TextAnalysisRequest):
    """Analyze text content using AI"""
    result = await ai_service.analyze_text(request.text)
    return result


@router.get("/dashboard", response_model=DashboardAnalytics)
async def get_dashboard_analytics(db: AsyncSession = Depends(get_db)):
    """Get dashboard analytics overview"""
    # Total posts
    total_posts_result = await db.execute(
        select(func.count(Post.id))
    )
    total_posts = total_posts_result.scalar() or 0
    
    # Total analytics
    analytics_result = await db.execute(
        select(
            func.sum(PostAnalytics.views),
            func.sum(PostAnalytics.likes),
            func.sum(PostAnalytics.comments)
        ).join(PostAnalytics, Post.id == PostAnalytics.post_id)
    )
    analytics_row = analytics_result.first()
    
    total_views = analytics_row[0] or 0 if analytics_row else 0
    total_likes = analytics_row[1] or 0 if analytics_row else 0
    total_comments = analytics_row[2] or 0 if analytics_row else 0
    
    # Top posts
    top_posts_result = await db.execute(
        select(Post)
        .join(PostAnalytics, Post.id == PostAnalytics.post_id)
        .order_by(PostAnalytics.views.desc())
        .limit(3)
    )
    top_posts = top_posts_result.scalars().all()
    
    # Platform metrics
    platform_metrics = []
    for platform in Platform:
        result = await db.execute(
            select(
                func.count(Post.id),
                func.avg(PostAnalytics.views),
                func.avg(PostAnalytics.likes),
                func.avg(PostAnalytics.comments)
            )
            .join(PostAnalytics, Post.id == PostAnalytics.post_id)
            .where(Post.platform == platform)
        )
        row = result.first()
        if row and row[0]:
            platform_metrics.append(PlatformMetrics(
                platform=platform.value,
                total_posts=row[0],
                avg_views=row[1] or 0,
                avg_likes=row[2] or 0,
                avg_comments=row[3] or 0
            ))
    
    return DashboardAnalytics(
        total_posts=total_posts,
        total_views=total_views,
        total_likes=total_likes,
        top_posts=list(top_posts),
        platform_metrics=platform_metrics
    )
