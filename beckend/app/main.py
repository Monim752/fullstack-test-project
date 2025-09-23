from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, SessionLocal, Base
from .scheduler import start_scheduler
from fastapi.middleware.cors import CORSMiddleware
from .crud import suggest_hashtags_and_time
from .schemas import HashtagSuggestion


Base.metadata.create_all(bind=engine)
app = FastAPI(title="AI Social Scheduler - Starter")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# run scheduler
start_scheduler()


# dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post('/schedule_post/', response_model=schemas.PostOut)
def schedule_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    db_post = crud.create_scheduled_post(db, post)
    return db_post


@app.get('/posts/', response_model=list[schemas.PostOut])
def list_posts(db: Session = Depends(get_db)):
    return crud.list_posts(db)


@app.get('/health')
def health():
    return {"status": "ok"}

@app.post('/ai/suggest/', response_model=HashtagSuggestion)
def ai_suggest(content: str):
    return suggest_hashtags_and_time(content)