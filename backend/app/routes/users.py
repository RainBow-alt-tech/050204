from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from app import db
from app.models import User, Role
from app.utils import (
    api_response,
    validate_page_params,
    validate_required,
    log_request,
    ResourceNotFoundException,
    DuplicateResourceException,
    ValidationException,
    UserValidator,
    Validator
)
from sqlalchemy import or_

users_bp = Blueprint('users', __name__)

@users_bp.route('', methods=['GET'])
@jwt_required()
@log_request
@validate_page_params
def get_users():
    from flask import g
    page = g.page
    per_page = g.per_page
    
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    role_id = request.args.get('role_id', type=int)
    
    query = User.query.join(Role)
    
    if search:
        query = query.filter(
            or_(
                User.username.contains(search),
                User.real_name.contains(search),
                User.phone.contains(search)
            )
        )
    
    if status:
        query = query.filter_by(status=status)
    
    if role_id:
        query = query.filter_by(role_id=role_id)
    
    pagination = query.order_by(User.created_at.desc()).paginate(
        page=page, 
        per_page=per_page, 
        error_out=False
    )
    
    items = []
    for user in pagination.items:
        user_dict = user.to_dict()
        user_dict['role_name'] = user.role.name if user.role else None
        items.append(user_dict)
    
    return api_response(
        data=items,
        message='获取成功',
        total=pagination.total,
        pages=pagination.pages,
        current_page=page
    )

@users_bp.route('/<int:user_id>', methods=['GET'])
@jwt_required()
@log_request
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    user_dict = user.to_dict()
    user_dict['role_name'] = user.role.name if user.role else None
    
    return api_response(
        data=user_dict,
        message='获取成功'
    )

@users_bp.route('', methods=['POST'])
@jwt_required()
@log_request
@validate_required([('username', str), ('real_name', str), ('role_id', int)])
def create_user():
    data = request.get_json()
    
    UserValidator.validate_create(data)
    
    if User.query.filter_by(username=data.get('username')).first():
        raise DuplicateResourceException('用户名已存在')
    
    if data.get('phone') and User.query.filter_by(phone=data.get('phone')).first():
        raise DuplicateResourceException('手机号已被使用')
    
    user = User(
        username=data.get('username'),
        real_name=data.get('real_name'),
        phone=data.get('phone'),
        email=data.get('email'),
        role_id=data.get('role_id'),
        status=data.get('status', 'active')
    )
    user.set_password(data.get('password', '123456'))
    
    db.session.add(user)
    db.session.commit()
    
    return api_response(
        data=user.to_dict(),
        message='创建成功',
        code=201
    )

@users_bp.route('/<int:user_id>', methods=['PUT'])
@jwt_required()
@log_request
def update_user(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    data = request.get_json()
    
    username = data.get('username')
    if username and username != user.username:
        if User.query.filter_by(username=username).first():
            raise DuplicateResourceException('用户名已存在')
        user.username = username
    
    phone = data.get('phone')
    if phone and phone != user.phone:
        if User.query.filter_by(phone=phone).first():
            raise DuplicateResourceException('手机号已被使用')
        if not Validator.validate_phone(phone):
            raise ValidationException('手机号格式错误')
        user.phone = phone
    
    email = data.get('email')
    if email and not Validator.validate_email(email):
        raise ValidationException('邮箱格式错误')
    
    user.real_name = data.get('real_name', user.real_name)
    user.email = data.get('email', user.email)
    user.role_id = data.get('role_id', user.role_id)
    user.status = data.get('status', user.status)
    
    password = data.get('password')
    if password:
        Validator.validate_length(password, '密码', min_len=6, max_len=50)
        user.set_password(password)
    
    db.session.commit()
    
    return api_response(
        data=user.to_dict(),
        message='更新成功'
    )

@users_bp.route('/<int:user_id>', methods=['DELETE'])
@jwt_required()
@log_request
def delete_user(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    if user.work_orders or user.notices:
        raise ValidationException('该用户有关联的数据，无法删除')
    
    db.session.delete(user)
    db.session.commit()
    
    return api_response(
        message='删除成功'
    )

@users_bp.route('/roles', methods=['GET'])
@jwt_required()
@log_request
def get_roles():
    roles = Role.query.all()
    
    return api_response(
        data=[{
            'id': role.id,
            'name': role.name,
            'description': role.description
        } for role in roles],
        message='获取成功'
    )

@users_bp.route('/<int:user_id>/reset-password', methods=['POST'])
@jwt_required()
@log_request
@validate_required([('password', str)])
def reset_password(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    data = request.get_json()
    password = data.get('password')
    
    Validator.validate_length(password, '密码', min_len=6, max_len=50)
    
    user.set_password(password)
    db.session.commit()
    
    return api_response(
        message='密码重置成功'
    )

@users_bp.route('/<int:user_id>/toggle-status', methods=['POST'])
@jwt_required()
@log_request
def toggle_status(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ResourceNotFoundException('用户不存在')
    
    user.status = 'inactive' if user.status == 'active' else 'active'
    db.session.commit()
    
    return api_response(
        data={
            'id': user.id,
            'status': user.status
        },
        message=f'状态已{"禁用" if user.status == "inactive" else "启用"}'
    )
