# from fastapi import APIRouter, Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from src.db.database import get_db
# from src.db.models.user import User
# from src.schemas.user import UserCreate, UserResponse
# from src.schemas.token import Token
# from src.core.security import hash_password, verify_password, create_access_token
# from src.core.email_utils import send_verification_email
# from src.core.logging import logger

# router = APIRouter(prefix="/auth", tags=["Authentication"])

# @router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
# async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
#     logger.info(f"Signup attempt: {user_data.email}")
#     existing = db.query(User).filter(User.email == user_data.email).first()
#     if existing:
#         logger.warning(f"Email already exists: {user_data.email}")
#         raise HTTPException(status_code=400, detail="Email already registered")
#     new_user = User(email=user_data.email, hashed_password=hash_password(user_data.password))
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     token = create_access_token({"sub": user_data.email, "purpose": "verify"})
#     try:
#         await send_verification_email(user_data.email, token)
#     except Exception as e:
#         logger.error(f"Email sending failed: {e}")
#     logger.info(f"User created: {user_data.email}")
#     return new_user

# @router.post("/login", response_model=Token)
# async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     logger.info(f"Login attempt: {form_data.username}")
#     user = db.query(User).filter(User.email == form_data.username).first()
#     if not user or not verify_password(form_data.password, user.hashed_password):
#         logger.warning(f"Invalid credentials: {form_data.username}")
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password")
#     access_token = create_access_token({"sub": user.email})
#     logger.info(f"User logged in: {form_data.username}")
#     return {"access_token": access_token, "token_type": "bearer"}



















from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.db.models.user import User
from src.schemas.user import UserCreate, UserResponse
from src.schemas.token import Token
from src.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    verify_token
)
from src.core.email_utils import (
    send_verification_email,
    send_password_reset_email
)
from src.core.logging import logger

router = APIRouter(prefix="/auth", tags=["Authentication"])


# =========================================================
# SIGNUP
# =========================================================
@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    logger.info(f"Signup attempt: {user_data.email}")

    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        logger.warning(f"Email already exists: {user_data.email}")
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
        is_verified=False
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # create verification token
    token = create_access_token(
        data={"sub": user_data.email, "purpose": "verify"}
    )

    try:
        await send_verification_email(user_data.email, token)
        logger.info(f"Verification email sent to {user_data.email}")
    except Exception as e:
        logger.error(f"Email sending failed: {e}")

    logger.info(f"User created: {user_data.email}")
    return new_user


# =========================================================
# LOGIN
# =========================================================
@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    logger.info(f"Login attempt: {form_data.username}")

    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        logger.warning(f"Invalid credentials: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # 🔒 BLOCK unverified users
    if not user.is_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Please verify your email first"
        )

    access_token = create_access_token({"sub": user.email})

    logger.info(f"User logged in: {user.email}")
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# =========================================================
# EMAIL VERIFICATION
# =========================================================
@router.get("/verify")
async def verify_email(token: str, db: Session = Depends(get_db)):
    logger.info("Email verification attempt")

    # 🔥 CRITICAL FIX: remove quotes / bad encoding
    token = token.strip().strip('"')

    payload = verify_token(token)
    if not payload or payload.get("purpose") != "verify":
        logger.warning("Invalid verification token")
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired verification link"
        )

    email = payload.get("sub")
    if not email:
        raise HTTPException(status_code=400, detail="Invalid verification link")

    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.is_verified:
        return {
            "message": "Email already verified! You can login now.",
            "verified": True
        }

    user.is_verified = True
    db.commit()

    logger.info(f"Email verified successfully: {email}")
    return {
        "message": "Email verified successfully! You can now login.",
        "verified": True
    }


# =========================================================
# RESEND VERIFICATION
# =========================================================
@router.post("/resend-verification")
async def resend_verification(email: str, db: Session = Depends(get_db)):
    logger.info(f"Resend verification request: {email}")

    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.is_verified:
        return {"message": "Email already verified"}

    token = create_access_token(
        data={"sub": email, "purpose": "verify"}
    )

    try:
        await send_verification_email(email, token)
        return {"message": "Verification email sent successfully"}
    except Exception as e:
        logger.error(f"Failed to send email: {e}")
        raise HTTPException(status_code=500, detail="Failed to send email")


# =========================================================
# FORGOT PASSWORD
# =========================================================
@router.post("/forgot-password")
async def forgot_password(email: str, db: Session = Depends(get_db)):
    logger.info(f"Password reset request: {email}")

    user = db.query(User).filter(User.email == email).first()
    if not user:
        return {"message": "If email exists, password reset link has been sent"}

    token = create_access_token(
        data={"sub": email, "purpose": "reset"}
    )

    try:
        await send_password_reset_email(email, token)
    except Exception as e:
        logger.error(f"Failed to send reset email: {e}")

    return {"message": "If email exists, password reset link has been sent"}
