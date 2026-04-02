import asyncio
import json
from fastapi import WebSocket
from src.core.logging import logger

class ConnectionManager:
    def __init__(self):
        self.active_connections: dict[int, WebSocket] = {}
    
    async def connect(self, websocket: WebSocket, user_id: int):
        self.active_connections[user_id] = websocket
        logger.info(f"WebSocket connected: user {user_id}")
    
    def disconnect(self, user_id: int):
        if user_id in self.active_connections:
            del self.active_connections[user_id]
            logger.info(f"WebSocket disconnected: user {user_id}")
    
    async def send_message(self, user_id: int, message: dict):
        if user_id in self.active_connections:
            await self.active_connections[user_id].send_text(json.dumps(message))
    
    async def stream_response(self, query: str, user_id: int) -> str:
        """Stream AI response in chunks"""
        chunks = [
            "I understand your question about ",
            f"'{query}'. ",
            "Let me provide a detailed response. ",
            "This demonstrates real-time streaming. ",
            "The response is sent in multiple chunks. "
        ]
        
        full_response = ""
        for chunk in chunks:
            full_response += chunk
            await self.send_message(user_id, {"type": "chunk", "data": chunk})
            await asyncio.sleep(0.3)
            logger.debug(f"Sent chunk to user {user_id}")
        
        await self.send_message(user_id, {"type": "done", "data": full_response})
        logger.info(f"Streaming complete for user {user_id}")
        return full_response

manager = ConnectionManager()