# from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
# from sqlalchemy.orm import Session
# from src.db.database import get_db
# from src.db.models.user import User, AIQuery
# from src.schemas.user import AIQueryCreate, AIQueryResponse
# from src.api.dependencies import get_current_user
# from src.services.ai_service import generate_ai_response
# from src.services.websocket_manager import manager
# from src.core.logging import logger

# router = APIRouter(prefix="/ai", tags=["AI"])

# @router.post("/query", response_model=AIQueryResponse)
# async def create_query(query_data: AIQueryCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
#     logger.info(f"AI query from {current_user.email}: {query_data.query[:50]}...")
#     response = await generate_ai_response(query_data.query)
#     ai_query = AIQuery(user_id=current_user.id, query=query_data.query, response=response)
#     db.add(ai_query)
#     db.commit()
#     db.refresh(ai_query)
#     logger.info(f"Query saved: ID {ai_query.id}")
#     return ai_query

# @router.websocket("/stream")
# async def websocket_stream(websocket: WebSocket, db: Session = Depends(get_db)):
#     await websocket.accept()
#     logger.info("WebSocket connection accepted")
#     user_id = None
#     try:
#         auth_data = await websocket.receive_json()
#         token = auth_data.get("token")
#         user_id = 1
#         await manager.connect(websocket, user_id)
#         while True:
#             data = await websocket.receive_json()
#             query = data.get("query")
#             logger.info(f"WebSocket query: {query[:50]}...")
#             response = await manager.stream_response(query, user_id)
#             ai_query = AIQuery(user_id=user_id, query=query, response=response)
#             db.add(ai_query)
#             db.commit()
#             logger.info(f"WebSocket query saved: ID {ai_query.id}")
#     except WebSocketDisconnect:
#         if user_id:
#             manager.disconnect(user_id)
#         logger.info("WebSocket disconnected")
#     except Exception as e:
#         logger.error(f"WebSocket error: {e}")
#         if user_id:
#             manager.disconnect(user_id)










from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from src.db.database import get_db
from src.db.models.user import User, AIQuery
from src.schemas.user import AIQueryCreate, AIQueryResponse
from src.api.dependencies import get_current_user
from src.services.ai_service import generate_ai_response
from src.services.websocket_manager import manager
from src.core.logging import logger
from src.core.security import verify_token

router = APIRouter(prefix="/ai", tags=["AI"])

@router.post("/query", response_model=AIQueryResponse)
async def create_query(query_data: AIQueryCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    logger.info(f"AI query from {current_user.email}: {query_data.query[:50]}...")
    response = await generate_ai_response(query_data.query)
    ai_query = AIQuery(user_id=current_user.id, query=query_data.query, response=response)
    db.add(ai_query)
    db.commit()
    db.refresh(ai_query)
    logger.info(f"Query saved: ID {ai_query.id}")
    return ai_query

@router.websocket("/stream")
async def websocket_stream(websocket: WebSocket, db: Session = Depends(get_db)):
    await websocket.accept()
    user_id = None
    try:
        auth_data = await websocket.receive_json()
        token = auth_data.get("token")

        payload = verify_token(token)
        if not payload:
            await websocket.close(code=1008)
            return

        email = payload.get("sub")
        user = db.query(User).filter(User.email == email).first()
        if not user:
            await websocket.close(code=1008)
            return

        user_id = user.id
        await manager.connect(websocket, user_id)

        while True:
            data = await websocket.receive_json()
            query = data.get("query")
            logger.info(f"WebSocket query: {query[:50]}...")
            response = await manager.stream_response(query, user_id)
            ai_query = AIQuery(user_id=user_id, query=query, response=response)
            db.add(ai_query)
            db.commit()
            logger.info(f"WebSocket query saved: ID {ai_query.id}")

    except WebSocketDisconnect:
        if user_id:
            manager.disconnect(user_id)
        logger.info("WebSocket disconnected")
    except Exception as e:
        if user_id:
            manager.disconnect(user_id)
        logger.error(f"WebSocket error: {e}")
