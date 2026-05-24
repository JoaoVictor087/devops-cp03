from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)
    from routes.company_routes import company_bp
    from routes.employee_routes import employee_bp

    app.register_blueprint(company_bp)
    app.register_blueprint(employee_bp)

    return app