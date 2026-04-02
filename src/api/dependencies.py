# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from sqlalchemy.orm import Session
# from src.db.database import get_db
# from src.db.models.user import User
# from src.core.security import verify_token
# from src.core.logging import logger

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# async def get_current_user(
#     token: str = Depends(oauth2_scheme),
#     db: Session = Depends(get_db)
# ) -> User:
#     payload = verify_token(token)
#     if not payload:
#         logger.warning("Invalid token provided")
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid authentication credentials"
#         )
    
#     email = payload.get("sub")
#     user = db.query(User).filter(User.email == email).first()
    
#     if not user:
#         logger.warning(f"User not found: {email}")
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="User not found"
#         )
    
#     logger.info(f"User authenticated: {email}")
#     return user





from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.db.models.user import User
from src.core.security import verify_token
from src.core.logging import logger

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


# =========================
# AUTHENTICATION
# =========================
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    Authentication:
    - Check JWT token
    - Get user from DB
    """
    payload = verify_token(token)
    if not payload:
        logger.warning("Invalid token provided")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

    email = payload.get("sub")
    user = db.query(User).filter(User.email == email).first()

    if not user:
        logger.warning(f"User not found: {email}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )

    logger.info(f"Authenticated user: {email}")
    return user


# =========================
# AUTHORIZATION
# =========================
def require_admin(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Authorization:
    - Only admin users are allowed
    """
    if getattr(current_user, "role", "user") != "admin":
        logger.warning(
            f"Unauthorized access attempt by user: {current_user.email}"
        )
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to perform this action",
        )

    logger.info(f"Admin access granted: {current_user.email}")
    return current_user
