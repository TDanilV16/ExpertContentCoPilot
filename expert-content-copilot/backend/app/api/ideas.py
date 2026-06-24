from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models import ContentIdea, IdeaStatus
from app.schemas import ContentIdeaCreate, ContentIdeaUpdate, ContentIdeaResponse, IdeaStatusEnum

router = APIRouter(prefix="/ideas", tags=["ideas"])


@router.get("/", response_model=List[ContentIdeaResponse])
async def get_ideas(
    skip: int = 0,
    limit: int = 50,
    status_filter: IdeaStatusEnum = None,
    category: str = None,
    db: AsyncSession = Depends(get_db)
):
    """Get all content ideas with optional filtering"""
    query = select(ContentIdea)
    
    if status_filter:
        query = query.where(ContentIdea.status == IdeaStatus(status_filter.value))
    if category:
        query = query.where(ContentIdea.category == category)
    
    query = query.offset(skip).limit(limit).order_by(ContentIdea.created_at.desc())
    
    result = await db.execute(query)
    ideas = result.scalars().all()
    
    return ideas


@router.get("/{idea_id}", response_model=ContentIdeaResponse)
async def get_idea(idea_id: int, db: AsyncSession = Depends(get_db)):
    """Get a specific idea by ID"""
    result = await db.execute(
        select(ContentIdea).where(ContentIdea.id == idea_id)
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    return idea


@router.post("/", response_model=ContentIdeaResponse, status_code=status.HTTP_201_CREATED)
async def create_idea(
    idea_data: ContentIdeaCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new content idea"""
    idea = ContentIdea(
        title=idea_data.title,
        description=idea_data.description,
        category=idea_data.category,
        tags=idea_data.tags,
        status=IdeaStatus.IDEA
    )
    
    db.add(idea)
    await db.flush()
    await db.refresh(idea)
    
    return idea


@router.put("/{idea_id}", response_model=ContentIdeaResponse)
async def update_idea(
    idea_id: int,
    idea_data: ContentIdeaUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a content idea"""
    result = await db.execute(
        select(ContentIdea).where(ContentIdea.id == idea_id)
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    update_data = idea_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(idea, field, value)
    
    await db.flush()
    await db.refresh(idea)
    
    return idea


@router.delete("/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_idea(idea_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a content idea"""
    result = await db.execute(
        select(ContentIdea).where(ContentIdea.id == idea_id)
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    await db.delete(idea)
    await db.flush()


@router.post("/{idea_id}/convert", response_model=ContentIdeaResponse)
async def convert_idea_to_post(idea_id: int, db: AsyncSession = Depends(get_db)):
    """Convert idea status to 'in_work'"""
    result = await db.execute(
        select(ContentIdea).where(ContentIdea.id == idea_id)
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    idea.status = IdeaStatus.IN_WORK
    
    await db.flush()
    await db.refresh(idea)
    
    return idea
