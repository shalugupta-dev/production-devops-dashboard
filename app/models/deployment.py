from datetime import datetime, timezone
from app.extensions import db


class Deployment(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    project_name = db.Column(
        db.String(100),
        nullable=False
    )

    environment = db.Column(
        db.String(50),
        nullable=False
    )

    version = db.Column(
        db.String(50),
        nullable=False
    )

    status = db.Column(
        db.String(30),
        default="Pending",
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self):
        return {
            "id": self.id,
            "project_name": self.project_name,
            "environment": self.environment,
            "version": self.version,
            "status": self.status,
            "created_at": self.created_at.isoformat()
        }