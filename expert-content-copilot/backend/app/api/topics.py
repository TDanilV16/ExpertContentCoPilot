from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models import ContentTopic
from app.schemas import ContentTopicCreate, ContentTopicResponse

router = APIRouter(prefix="/topics", tags=["topics"])


@router.get("/", response_model=List[ContentTopicResponse])
async def get_topics(db: AsyncSession = Depends(get_db)):
    """Get all content topics for 3D graph"""
    result = await db.execute(select(ContentTopic))
    topics = result.scalars().all()
    return topics


@router.get("/graph", response_model=List[dict])
async def get_graph_data(db: AsyncSession = Depends(get_db)):
    """Get graph data for 3D visualization"""
    result = await db.execute(select(ContentTopic))
    topics = result.scalars().all()
    
    # Format for Three.js force-directed graph
    nodes = []
    links = []
    
    for topic in topics:
        nodes.append({
            "id": topic.id,
            "name": topic.name,
            "category": topic.category,
            "color": topic.color,
            "description": topic.description
        })
        
        if topic.parent_id:
            links.append({
                "source": topic.parent_id,
                "target": topic.id
            })
    
    return {"nodes": nodes, "links": links}


@router.post("/", response_model=ContentTopicResponse)
async def create_topic(
    topic_data: ContentTopicCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new content topic"""
    topic = ContentIdea(
        name=topic_data.name,
        description=topic_data.description,
        category=topic_data.category,
        color=topic_data.color,
        parent_id=topic_data.parent_id
    )
    
    db.add(topic)
    await db.flush()
    await db.refresh(topic)
    
    return topic


@router.delete("/{topic_id}", status_code=204)
async def delete_topic(topic_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a topic"""
    result = await db.execute(
        select(ContentTopic).where(ContentTopic.id == topic_id)
    )
    topic = result.scalar_one_or_none()
    
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    await db.delete(topic)
    await db.flush()
