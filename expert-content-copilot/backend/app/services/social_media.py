from typing import Optional, Dict, Any
import httpx
from app.core.config import settings


class TelegramService:
    """Service for Telegram Bot API integration"""
    
    def __init__(self):
        self.base_url = "https://api.telegram.org"
        self.bot_token = settings.TELEGRAM_BOT_TOKEN
    
    async def send_message(self, chat_id: str, text: str, 
                          parse_mode: str = "HTML") -> Optional[Dict[str, Any]]:
        """Send message to Telegram channel/chat"""
        if not self.bot_token:
            return None
        
        url = f"{self.base_url}/bot{self.bot_token}/sendMessage"
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    url,
                    json={
                        "chat_id": chat_id,
                        "text": text,
                        "parse_mode": parse_mode
                    },
                    timeout=30.0
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            print(f"Telegram error: {e}")
            return None
    
    async def get_channel_stats(self, channel_id: str) -> Optional[Dict[str, Any]]:
        """Get channel statistics"""
        if not self.bot_token:
            return None
        
        # Note: Full stats require Telegram Bot API premium features
        # This is a simplified version
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/bot{self.bot_token}/getChat",
                    params={"chat_id": channel_id},
                    timeout=10.0
                )
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "members": data.get("result", {}).get("members_count", 0),
                        "description": data.get("result", {}).get("description", "")
                    }
        except Exception as e:
            print(f"Telegram stats error: {e}")
        
        return None
    
    async def get_message_views(self, chat_id: str, message_id: int) -> int:
        """Get message view count"""
        # This requires additional Bot API setup
        # Returning mock data for demo
        return 0


class VKService:
    """Service for VKontakte API integration"""
    
    def __init__(self):
        self.base_url = "https://api.vk.com/method"
        self.access_token = settings.VK_ACCESS_TOKEN
        self.group_id = settings.VK_GROUP_ID
        self.api_version = "5.131"
    
    async def post_to_wall(self, message: str, attachments: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Post to VK group wall"""
        if not self.access_token:
            return None
        
        params = {
            "owner_id": f"-{self.group_id}" if self.group_id else None,
            "message": message,
            "access_token": self.access_token,
            "v": self.api_version
        }
        
        if attachments:
            params["attachments"] = attachments
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/wall.post",
                    data=params,
                    timeout=30.0
                )
                response.raise_for_status()
                data = response.json()
                if "response" in data:
                    return data["response"]
        except Exception as e:
            print(f"VK error: {e}")
        
        return None
    
    async def get_group_stats(self) -> Optional[Dict[str, Any]]:
        """Get group statistics"""
        if not self.access_token or not self.group_id:
            return None
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/stats.get",
                    params={
                        "group_id": self.group_id,
                        "access_token": self.access_token,
                        "v": self.api_version
                    },
                    timeout=10.0
                )
                response.raise_for_status()
                data = response.json()
                if "response" in data:
                    return data["response"]
        except Exception as e:
            print(f"VK stats error: {e}")
        
        return None
    
    async def get_post_reach(self, post_id: int) -> Dict[str, int]:
        """Get post reach statistics"""
        # Simplified version - returns mock data for demo
        return {
            "reach": 0,
            "likes": 0,
            "comments": 0,
            "shares": 0
        }


# Singleton instances
telegram_service = TelegramService()
vk_service = VKService()
