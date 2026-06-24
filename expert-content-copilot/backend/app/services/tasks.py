from celery import Celery
from datetime import datetime
import asyncio

from app.core.config import settings
from app.services.social_media import telegram_service, vk_service
from app.models import Post, Platform

# Celery configuration
celery_app = Celery(
    "expert_content",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)


@celery_app.task
def publish_post_task(post_id: int, platform: str, content: str):
    """Background task to publish post to social media"""
    try:
        if platform == "telegram":
            # Send to Telegram
            result = asyncio.run(telegram_service.send_message(
                chat_id="@your_channel",  # Replace with actual channel
                text=content
            ))
            if result:
                return {"success": True, "external_id": result.get("result", {}).get("message_id")}
        
        elif platform == "vkontakte":
            # Post to VK
            result = asyncio.run(vk_service.post_to_wall(message=content))
            if result:
                return {"success": True, "external_id": result.get("post_id")}
        
        return {"success": False, "error": "Platform not supported"}
    
    except Exception as e:
        return {"success": False, "error": str(e)}


@celery_app.task
def collect_analytics_task():
    """Background task to collect analytics from all platforms"""
    # This would collect analytics from Telegram and VK
    # and update the database
    return {"status": "completed"}


@celery_app.task
def scheduled_publish_task(post_id: int):
    """Task to publish scheduled posts"""
    # This would be triggered by Celery Beat
    # Check if post should be published and publish it
    return {"status": "published", "post_id": post_id}
