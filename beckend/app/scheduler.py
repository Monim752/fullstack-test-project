from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from .database import SessionLocal
from .crud import get_due_posts, update_status
import time


scheduler = BackgroundScheduler()


def mock_publish(post):
    # Replace with real API calls to each platform (mocked here)
    print(f"Publishing post {post.id} to: {post.platforms}. Content: {post.content[:50]}")
    # emulate success
    return True


def check_and_publish():
    db = SessionLocal()
    try:
        now = datetime.utcnow()
        due = get_due_posts(db, now)
        for p in due:
            success = mock_publish(p)
            update_status(db, p.id, 'published' if success else 'failed')
    finally:
        db.close()


def start_scheduler():
    scheduler.add_job(check_and_publish, 'interval', seconds=10)
    scheduler.start()