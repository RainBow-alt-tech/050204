from flask import Flask, jsonify, g
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, get_jwt_identity
from flask_cors import CORS
from config import Config
import logging
from datetime import datetime

db = SQLAlchemy()
jwt = JWTManager()

def configure_logging(app):
    if not app.debug:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        ))
        app.logger.addHandler(handler)
        app.logger.setLevel(logging.INFO)
    
    sqlalchemy_logger = logging.getLogger('sqlalchemy.engine')
    sqlalchemy_logger.setLevel(logging.WARNING)

def register_error_handlers(app):
    from app.utils import api_error
    from app.utils.exceptions import (
        BusinessException,
        ValidationException,
        ResourceNotFoundException,
        AuthorizationException,
        AuthenticationException,
        DuplicateResourceException
    )
    
    @app.errorhandler(BusinessException)
    def handle_business_exception(e):
        return api_error(e.message, e.code, e.errors)
    
    @app.errorhandler(ValidationException)
    def handle_validation_exception(e):
        return api_error(e.message, 400, e.errors)
    
    @app.errorhandler(ResourceNotFoundException)
    def handle_resource_not_found(e):
        return api_error(e.message, 404)
    
    @app.errorhandler(AuthorizationException)
    def handle_authorization(e):
        return api_error(e.message, 403)
    
    @app.errorhandler(AuthenticationException)
    def handle_authentication(e):
        return api_error(e.message, 401)
    
    @app.errorhandler(DuplicateResourceException)
    def handle_duplicate(e):
        return api_error(e.message, 409)
    
    @app.errorhandler(400)
    def bad_request(e):
        return api_error('请求参数错误', 400)
    
    @app.errorhandler(404)
    def not_found(e):
        return api_error('请求的资源不存在', 404)
    
    @app.errorhandler(405)
    def method_not_allowed(e):
        return api_error('请求方法不允许', 405)
    
    @app.errorhandler(500)
    def internal_server_error(e):
        app.logger.error(f'Internal Server Error: {str(e)}', exc_info=True)
        return api_error('服务器内部错误，请稍后重试', 500)
    
    @app.errorhandler(Exception)
    def handle_all_exceptions(e):
        if isinstance(e, BusinessException):
            raise e
        
        app.logger.error(f'Unhandled Exception: {str(e)}', exc_info=True)
        return api_error('服务器内部错误，请稍后重试', 500)

def register_jwt_callbacks(app):
    from app.utils import api_error
    
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return api_error('登录已过期，请重新登录', 401)
    
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return api_error('无效的认证令牌', 401)
    
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return api_error('缺少认证令牌', 401)
    
    @jwt.user_lookup_loader
    def user_lookup_callback(_jwt_header, jwt_data):
        from app.models import User
        identity = jwt_data['sub']
        return User.query.get(identity)
    
    @app.before_request
    def set_user_context():
        try:
            identity = get_jwt_identity()
            g.user_id = identity
        except Exception:
            g.user_id = None

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    configure_logging(app)
    
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)

    register_jwt_callbacks(app)
    register_error_handlers(app)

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

    app.logger.info('Property Management Application started')

    return app
