from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

db=SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id=db.Column(db.Integer, primary_key=True)
    username=db.Column(db.String(80), unique=True, nullable=False)
    password=db.Column(db.String(255), nullable=False)
    role=db.Column(db.String(20),default="user")

class Job(db.Model):
    __tablename__ = "jobs"
    id=db.Column(db.Integer, primary_key=True)
    job_id=db.Column(db.String(100), unique=True, nullable=False)
    task=db.Column(db.String(100))
    status=db.Column(db.String(20), default="queued")
    retries=db.Column(db.Integer, default=0)
    owner_id=db.Column(db.Integer, db.ForeignKey("users.id") )
    created_at=db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    owner=db.relationship("User") 