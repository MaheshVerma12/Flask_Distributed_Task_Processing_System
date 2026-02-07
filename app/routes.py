from flask import Blueprint, request, jsonify 
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt 
from .models import Job
from .job_service import create_job 
from .decorators import role_required   

route_bp=Blueprint("api", __name__)

@route_bp.route("/jobs", methods=["POST"])
@jwt_required()
def submit_job():
    username_value=get_jwt_identity()
    task=request.json["task"]
    job_id=create_job(task_value=task, username=username_value) 
    return jsonify({"job_id":job_id}), 201 

@route_bp.route("/jobs", methods=["GET"])
@jwt_required()
def list_jobs():
    claims=get_jwt()
    username=get_jwt_identity()

    if claims["role"]=="admin":
        jobs=Job.query.all()
    else:
        jobs=Job.query.join(Job.owner).filter_by(username=username)

    return jsonify([
        {
            "job_id":j.job_id,
            "task":j.task,
            "status":j.status,
            "retries":j.retries
        } for j in jobs 
    ])


@route_bp.route("/admin/dlq", methods=["GET"])
@role_required("admin")
def view_dlq():
    from .redis_client import get_redis 
    r=get_redis()

    entries=r.xrange("jobs-dead-letter")
    return jsonify(entries) 
