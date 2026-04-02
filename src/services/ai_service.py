# import asyncio
# from src.core.logging import logger

# async def generate_ai_response(query: str) -> str:
#     """Simulate AI response generation"""
#     logger.info(f"Generating AI response for: {query[:50]}...")
    
#     await asyncio.sleep(0.5)  # Simulate processing
    
#     response = f"AI Response: I understand your question about '{query}'. Here's a simulated intelligent response to demonstrate the system's capabilities."
    
#     logger.info("AI response generated")
#     return response

from groq import Groq
from src.core.config import settings
from src.core.logging import logger

client = Groq(api_key=settings.GROQ_API_KEY)

async def generate_ai_response(query: str) -> str:
    """Generate AI response using Groq API"""
    logger.info(f"Generating AI response using Groq for: {query[:50]}...")

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": query}
        ]
    )

    response = completion.choices[0].message.content
    logger.info("Groq AI response generated")
    return response
