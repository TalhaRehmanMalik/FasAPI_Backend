# from datetime import datetime
# from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean
# from sqlalchemy.orm import relationship
# from src.db.database import Base

# class User(Base):
#     __tablename__ = "users"
    
#     id = Column(Integer, primary_key=True, index=True)
#     email = Column(String, unique=True, index=True, nullable=False)
#     hashed_password = Column(String, nullable=False)
#     is_verified = Column(Boolean, default=False)
#     created_at = Column(DateTime, default=datetime.utcnow)
    
#     queries = relationship("AIQuery", back_populates="user")

# class AIQuery(Base):
#     __tablename__ = "ai_queries"
    
#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"))
#     query = Column(Text, nullable=False)
#     response = Column(Text)
#     created_at = Column(DateTime, default=datetime.utcnow)
    
#     user = relationship("User", back_populates="queries")





from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from src.db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_verified = Column(Boolean, default=False)
    role = Column(String, default="user")  # admin / user
    created_at = Column(DateTime, default=datetime.utcnow)

    queries = relationship("AIQuery", back_populates="user")

class AIQuery(Base):
    __tablename__ = "ai_queries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    query = Column(Text, nullable=False)
    response = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="queries")
