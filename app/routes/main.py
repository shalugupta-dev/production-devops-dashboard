
from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required
import psutil

from app.models import Deployment

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_required
def dashboard():

    total = Deployment.query.count()
    successful = Deployment.query.filter_by(status="Success").count()
    failed = Deployment.query.filter_by(status="Failed").count()
    pending = Deployment.query.filter_by(status="Pending").count()

    search = request.args.get("search", "").strip()
    environment = request.args.get("environment", "").strip()
    status = request.args.get("status", "").strip()

    query = Deployment.query

    if search:
        query = query.filter(
            Deployment.project_name.ilike(f"%{search}%")
        )

    allowed_environments = ["Development", "Staging", "Production"]

    if environment in allowed_environments:
        query = query.filter_by(environment=environment)
    else:
        environment = ""

    allowed_statuses = ["Pending", "Success", "Failed"]

    if status in allowed_statuses:
        query = query.filter_by(status=status)
    else:
        status = ""

    deployments = query.order_by(
        Deployment.created_at.desc()
    ).all()

    return render_template(
        "index.html",
        deployments=deployments,
        total=total,
        successful=successful,
        failed=failed,
        pending=pending,
        search=search,
        selected_environment=environment,
        selected_status=status
    )


@main_bp.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Production DevOps Dashboard"
    })


@main_bp.route("/api/monitoring")
@login_required
def monitoring():

    cpu = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:/")

    return jsonify({
        "cpu": round(cpu, 1),
        "memory": round(memory.percent, 1),
        "disk": round(disk.percent, 1),
        "server": "Online"
    })
