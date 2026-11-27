
import os


class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "change-this-secret-before-production"
    )

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///devops_dashboard.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
