from sqlalchemy.orm import Session
from . import models
from datetime import datetime
import json
import random
from datetime import datetime, timedelta


def create_scheduled_post(db: Session, post):
    db_post = models.ScheduledPost(
    content=post.content,
    image_url=str(post.image_url),
    platforms=','.join(post.platforms),
    scheduled_time=post.scheduled_time,
    status='scheduled'
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def list_posts(db: Session):
    return db.query(models.ScheduledPost).order_by(models.ScheduledPost.scheduled_time.desc()).all()


def update_status(db: Session, post_id: int, status: str):
    p = db.query(models.ScheduledPost).filter(models.ScheduledPost.id == post_id).first()
    if not p:
        return None
    p.status = status
    db.commit()
    db.refresh(p)
    return p


def get_due_posts(db: Session, now: datetime):
    return db.query(models.ScheduledPost).filter(models.ScheduledPost.scheduled_time <= now, models.ScheduledPost.status == 'scheduled').all()


def suggest_hashtags_and_time(content: str):
    keywords = [w.strip("#.,!?").lower() for w in content.split()]
    hashtags = [f"#{kw}" for kw in keywords if len(kw) > 3][:5]

    if not hashtags:
        hashtags = ["#trending", "#social", "#post"]

    best_time = datetime.utcnow() + timedelta(hours=2)

    return {"hashtags": hashtags, "best_time": best_time}