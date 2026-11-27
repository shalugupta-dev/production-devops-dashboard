
from flask import Blueprint, request, jsonify
from flask_login import login_required

from app.extensions import db
from app.models import Deployment


deployment_bp = Blueprint(
    "deployments",
    __name__,
    url_prefix="/api/deployments"
)


# GET: Fetch all deployments
@deployment_bp.route("/", methods=["GET"])
@login_required
def get_deployments():

    deployments = Deployment.query.order_by(
        Deployment.created_at.desc()
    ).all()

    return jsonify([
        deployment.to_dict()
        for deployment in deployments
    ])


# POST: Create new deployment
@deployment_bp.route("/", methods=["POST"])
@login_required
def create_deployment():

    data = request.get_json(silent=True) or {}

    required = [
        "project_name",
        "environment",
        "version"
    ]

    if any(
        not isinstance(data.get(field), str)
        or not data[field].strip()
        for field in required
    ):
        return jsonify({
            "error": "All fields are required"
        }), 400

    deployment = Deployment(
        project_name=data["project_name"].strip(),
        environment=data["environment"].strip(),
        version=data["version"].strip(),
        status="Pending"
    )

    db.session.add(deployment)
    db.session.commit()

    return jsonify(deployment.to_dict()), 201


# PUT: Update deployment status
@deployment_bp.route("/<int:id>", methods=["PUT"])
@login_required
def update_deployment(id):

    deployment = db.session.get(Deployment, id)

    if deployment is None:
        return jsonify({
            "error": "Deployment not found"
        }), 404

    data = request.get_json(silent=True) or {}

    allowed_statuses = [
        "Pending",
        "Success",
        "Failed"
    ]

    if "status" not in data:
        return jsonify({
            "error": "Status field is required"
        }), 400

    if data["status"] not in allowed_statuses:
        return jsonify({
            "error": "Invalid status"
        }), 400

    deployment.status = data["status"]

    db.session.commit()

    return jsonify(deployment.to_dict())


# DELETE: Delete deployment
@deployment_bp.route("/<int:id>", methods=["DELETE"])
@login_required
def delete_deployment(id):

    deployment = db.session.get(Deployment, id)

    if deployment is None:
        return jsonify({
            "error": "Deployment not found"
        }), 404

    db.session.delete(deployment)
    db.session.commit()

    return jsonify({
        "message": "Deployment deleted successfully"
    }), 200
