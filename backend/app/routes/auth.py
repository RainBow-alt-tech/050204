from flask import Blueprint, request, g
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from app import db
from app.models import User, Role
from app.utils import (
    api_response, 
    validate_required, 
    log_request,
    AuthenticationException,
    AuthorizationException,
    ValidationException,
    ResourceNotFoundException,
    Validator
)

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
@log_request
@validate_required([('username', str), ('password', str)])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        raise ValidationException('用户名和密码不能为空')
    
    user = User.query.filter_by(username=username).first()
    
    if not user or not user.check_password(password):
        raise AuthenticationException('用户名或密码错误')
    
    if user.status != 'active':
        raise AuthorizationException('用户已被禁用')
    
    access_token = create_access_token(identity=user.id)
    refresh_token = create_refresh_token(identity=user.id)
    
    return api_response(
        data={
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': user.to_dict()
        },
        message='登录成功'
    )

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
@log_request
def refresh():
    identity = get_jwt_identity()
    access_token = create_access_token(identity=identity)
    return api_response(
        data={'access_token': access_token},
        message='Token刷新成功'
    )

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
@log_request
def get_current_user():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    user_data = user.to_dict()
    user_data['role_name'] = user.role.name if user.role else None
    user_data['role_description'] = user.role.description if user.role else None
    
    return api_response(
        data=user_data,
        message='获取成功'
    )

@auth_bp.route('/change-password', methods=['POST'])
@jwt_required()
@log_request
@validate_required([('old_password', str), ('new_password', str)])
def change_password():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    data = request.get_json()
    old_password = data.get('old_password')
    new_password = data.get('new_password')
    
    if not old_password or not new_password:
        raise ValidationException('旧密码和新密码不能为空')
    
    Validator.validate_length(new_password, '新密码', min_len=6, max_len=50)
    
    if not user.check_password(old_password):
        raise ValidationException('旧密码错误')
    
    user.set_password(new_password)
    db.session.commit()
    
    return api_response(
        message='密码修改成功'
    )

@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
@log_request
def update_profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    data = request.get_json()
    
    allowed_fields = ['real_name', 'phone', 'email']
    
    if data.get('phone') and not Validator.validate_phone(data.get('phone')):
        raise ValidationException('手机号格式错误')
    
    if data.get('email') and not Validator.validate_email(data.get('email')):
        raise ValidationException('邮箱格式错误')
    
    for field in allowed_fields:
        if field in data:
            setattr(user, field, data[field])
    
    db.session.commit()
    
    return api_response(
        data=user.to_dict(),
        message='个人信息更新成功'
    )

@auth_bp.route('/permissions', methods=['GET'])
@jwt_required()
@log_request
def get_permissions():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    role = user.role
    permissions = []
    
    if role:
        if role.name == 'admin':
            permissions = [
                'user:create', 'user:read', 'user:update', 'user:delete',
                'owner:create', 'owner:read', 'owner:update', 'owner:delete',
                'house:create', 'house:read', 'house:update', 'house:delete',
                'parking:create', 'parking:read', 'parking:update', 'parking:delete',
                'bill:create', 'bill:read', 'bill:update', 'bill:delete', 'bill:pay',
                'workorder:create', 'workorder:read', 'workorder:update', 'workorder:delete',
                'notice:create', 'notice:read', 'notice:update', 'notice:delete',
                'visitor:create', 'visitor:read', 'visitor:update', 'visitor:delete',
                'dashboard:read'
            ]
        elif role.name == 'user':
            permissions = [
                'owner:read', 'owner:create', 'owner:update',
                'house:read', 'parking:read',
                'bill:read', 'bill:pay',
                'workorder:create', 'workorder:read',
                'notice:read',
                'visitor:create', 'visitor:read',
                'dashboard:read'
            ]
        else:
            permissions = [
                'owner:read', 'house:read', 'parking:read',
                'bill:read', 'workorder:read', 'notice:read', 'visitor:read'
            ]
    
    return api_response(
        data={
            'role': role.name if role else None,
            'permissions': permissions
        },
        message='获取成功'
    )
