"""
Dog Gallery API - FastAPI Backend
Features:
- Like/Unlike images with persistent database storage
- Track recently viewed breeds
- CORS enabled for frontend
- SQLite database for data persistence
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, String, Integer, DateTime, func
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
from typing import List
import os

# ===== DATABASE SETUP =====
DATABASE_URL = "sqlite:///./dog_gallery.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ===== DATABASE MODELS =====
class LikedImage(Base):
    __tablename__ = "liked_images"
    
    id = Column(Integer, primary_key=True, index=True)
    breed = Column(String, index=True)
    image_index = Column(Integer)
    image_url = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class ViewedBreed(Base):
    __tablename__ = "viewed_breeds"
    
    id = Column(Integer, primary_key=True, index=True)
    breed = Column(String, index=True)
    viewed_at = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# ===== PYDANTIC MODELS =====
class LikeRequest(BaseModel):
    breed: str
    image_index: int
    image_url: str

class UnlikeRequest(BaseModel):
    breed: str
    image_index: int

class ViewedRequest(BaseModel):
    breed: str

class LikeResponse(BaseModel):
    id: int
    breed: str
    image_index: int
    image_url: str
    created_at: datetime

    class Config:
        from_attributes = True

class ViewedResponse(BaseModel):
    breed: str
    viewed_at: datetime

    class Config:
        from_attributes = True

# ===== FASTAPI APP =====
app = FastAPI(
    title="Dog Gallery API",
    description="API for managing liked images and viewed breeds",
    version="1.0.0"
)

# ===== CORS CONFIGURATION =====
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== DEPENDENCY =====
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ===== HEALTH CHECK =====
@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "API is running"}

# ===== LIKE ENDPOINTS =====
@app.post("/api/likes", response_model=LikeResponse)
async def like_image(request: LikeRequest, db: Session = Depends(get_db)):
    """Like an image - stores to database"""
    try:
        # Check if already liked
        existing = db.query(LikedImage).filter(
            LikedImage.breed == request.breed,
            LikedImage.image_index == request.image_index
        ).first()
        
        if existing:
            return existing
        
        # Create new like
        like = LikedImage(
            breed=request.breed,
            image_index=request.image_index,
            image_url=request.image_url
        )
        db.add(like)
        db.commit()
        db.refresh(like)
        return like
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/api/likes")
async def unlike_image(request: UnlikeRequest, db: Session = Depends(get_db)):
    """Unlike an image - removes from database"""
    try:
        like = db.query(LikedImage).filter(
            LikedImage.breed == request.breed,
            LikedImage.image_index == request.image_index
        ).first()
        
        if not like:
            raise HTTPException(status_code=404, detail="Like not found")
        
        db.delete(like)
        db.commit()
        return {"message": "Image unliked successfully"}
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/likes")
async def get_likes(db: Session = Depends(get_db)):
    """Get all liked images from database"""
    try:
        likes = db.query(LikedImage).all()
        return {
            "likes": [
                {
                    "breed": like.breed,
                    "image_index": like.image_index,
                    "image_url": like.image_url,
                    "created_at": like.created_at
                }
                for like in likes
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# ===== VIEWED BREEDS ENDPOINTS =====
@app.post("/api/viewed")
async def track_viewed_breed(request: ViewedRequest, db: Session = Depends(get_db)):
    """Track a viewed breed"""
    try:
        # Remove older entry if exists (to keep last viewed at top)
        db.query(ViewedBreed).filter(ViewedBreed.breed == request.breed).delete()
        
        # Add new viewed entry
        viewed = ViewedBreed(breed=request.breed)
        db.add(viewed)
        db.commit()
        db.refresh(viewed)
        return {"message": "Breed view tracked", "breed": request.breed}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/viewed")
async def get_viewed_breeds(db: Session = Depends(get_db)):
    """Get last 5 viewed breeds"""
    try:
        viewed_breeds = db.query(ViewedBreed).order_by(
            ViewedBreed.viewed_at.desc()
        ).limit(5).all()
        
        return {
            "viewed_breeds": [
                {"breed": vb.breed, "viewed_at": vb.viewed_at}
                for vb in viewed_breeds
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# ===== STATISTICS ENDPOINTS =====
@app.get("/api/stats")
async def get_statistics(db: Session = Depends(get_db)):
    """Get statistics about likes and views"""
    try:
        total_likes = db.query(func.count(LikedImage.id)).scalar()
        total_breeds_with_likes = db.query(func.count(func.distinct(LikedImage.breed))).scalar()
        total_viewed = db.query(func.count(func.distinct(ViewedBreed.breed))).scalar()
        
        return {
            "total_likes": total_likes or 0,
            "total_breeds_with_likes": total_breeds_with_likes or 0,
            "total_breeds_viewed": total_viewed or 0
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# ===== ROOT ENDPOINT =====
@app.get("/")
async def root():
    """API Info"""
    return {
        "message": "🐕 Dog Gallery API",
        "endpoints": {
            "health": "/api/health",
            "likes": {
                "post": "/api/likes (like an image)",
                "delete": "/api/likes (unlike an image)",
                "get": "/api/likes (get all likes)"
            },
            "viewed": {
                "post": "/api/viewed (track viewed breed)",
                "get": "/api/viewed (get recent breeds)"
            },
            "stats": "/api/stats (get statistics)"
        }
    }

# ===== RUN SERVER =====
if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Dog Gallery API...")
    print("📍 Server running at http://localhost:8000")
    print("📚 API Docs at http://localhost:8000/docs")
    uvicorn.run(app, host="127.0.0.1", port=8000)

