import uuid 
import json 
from flask import current_app 
from .redis_client import get_redis 
from .models import db, Job, User 

STREAM="jobs-stream"
DLQ_STREAM="jobs-dead-letter"
PUBSUB="job-updates"

def create_job(task_value, username):
    job_id_value=str(uuid.uuid4())
    user=User.query.filter_by(username=username).first()
    job=Job(job_id=job_id_value, task=task_value, owner_id=user.id)
    db.session.add(job)
    db.session.commit()

    r=get_redis()
    r.xadd(STREAM, {"job_id":job_id_value}) 

    return job_id_value 

def update_status(job_id, status):
    job=Job.query.filter_by(job_id=job_id).first()
    if job:
        job.status=status 
        db.session.commit()

    r=get_redis()
    r.publish(PUBSUB, json.dumps({"job_id":job_id, "status":status}))

def handle_failure(job_id, error):
    job=Job.query.filter_by(job_id=job_id).first()
    if not job:
        return 
    job.retries += 1
    db.session.commit()

    r=get_redis()

    if job.retries >= current_app.config["MAX_JOB_RETRIES"]:
        job.status="failed"
        db.session.commit()

        r.xadd(DLQ_STREAM, {
                "job_id":job_id,
                "error":str(error) 
        })

    else:   
        r.xadd(STREAM, 
               {
                   "job_id":job_id
               })