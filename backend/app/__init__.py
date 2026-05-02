from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from config import Config

db = SQLAlchemy()
jwt = JWTManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    jwt.init_app(app)
    CORS(app)

    from app.routes.auth import auth_bp
    from app.routes.users import users_bp
    from app.routes.owners import owners_bp
    from app.routes.houses import houses_bp
    from app.routes.parking_spaces import parking_spaces_bp
    from app.routes.bills import bills_bp
    from app.routes.work_orders import work_orders_bp
    from app.routes.notices import notices_bp
    from app.routes.visitors import visitors_bp
    from app.routes.dashboard import dashboard_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(owners_bp, url_prefix='/api/owners')
    app.register_blueprint(houses_bp, url_prefix='/api/houses')
    app.register_blueprint(parking_spaces_bp, url_prefix='/api/parking-spaces')
    app.register_blueprint(bills_bp, url_prefix='/api/bills')
    app.register_blueprint(work_orders_bp, url_prefix='/api/work-orders')
    app.register_blueprint(notices_bp, url_prefix='/api/notices')
    app.register_blueprint(visitors_bp, url_prefix='/api/visitors')
    app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')

    return app
