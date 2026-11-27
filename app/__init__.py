
from flask import Flask
from app.config import Config
from app.extensions import db, migrate, login_manager
from app.routes import main_bp, deployment_bp, auth_bp
from app.models import Deployment, User


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


def create_app(config_class=Config):

    app = Flask(__name__)

    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(deployment_bp)
    app.register_blueprint(auth_bp)

    @app.cli.command("seed")
    def seed_data():

        if Deployment.query.count() > 0:
            print("Sample data already exists.")
            return

        samples = [
            Deployment(
                project_name="Ecommerce Application",
                environment="Production",
                version="v1.0.0",
                status="Success"
            ),
            Deployment(
                project_name="Student Management",
                environment="Development",
                version="v2.1.0",
                status="Pending"
            ),
            Deployment(
                project_name="Flask API",
                environment="Staging",
                version="v1.2.0",
                status="Failed"
            )
        ]

        db.session.add_all(samples)
        db.session.commit()

        print("Sample deployments created.")

    return app
