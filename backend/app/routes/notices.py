from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Notice

notices_bp = Blueprint('notices', __name__)

@notices_bp.route('', methods=['GET'])
@jwt_required()
def get_notices():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    notice_type = request.args.get('notice_type', '')
    status = request.args.get('status', '')
    
    query = Notice.query
    
    if notice_type:
        query = query.filter_by(notice_type=notice_type)
    
    if status:
        query = query.filter_by(status=status)
    
    pagination = query.order_by(Notice.is_top.desc(), Notice.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [notice.to_dict() for notice in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@notices_bp.route('/public', methods=['GET'])
def get_public_notices():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    notice_type = request.args.get('notice_type', '')
    
    today = datetime.now().date()
    query = Notice.query.filter_by(status='published')
    query = query.filter(
        (Notice.start_date.is_(None) | (Notice.start_date <= today)) &
        (Notice.end_date.is_(None) | (Notice.end_date >= today))
    )
    
    if notice_type:
        query = query.filter_by(notice_type=notice_type)
    
    pagination = query.order_by(Notice.is_top.desc(), Notice.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [notice.to_dict() for notice in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@notices_bp.route('/<int:notice_id>', methods=['GET'])
@jwt_required(optional=True)
def get_notice(notice_id):
    notice = Notice.query.get(notice_id)
    if not notice:
        return jsonify({'message': '公告不存在'}), 404
    
    notice.view_count += 1
    db.session.commit()
    
    return jsonify(notice.to_dict())

@notices_bp.route('', methods=['POST'])
@jwt_required()
def create_notice():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    notice = Notice(
        title=data.get('title'),
        content=data.get('content'),
        notice_type=data.get('notice_type', 'announcement'),
        priority=data.get('priority', 'normal'),
        is_top=data.get('is_top', False),
        start_date=data.get('start_date'),
        end_date=data.get('end_date'),
        status=data.get('status', 'published'),
        creator_id=user_id,
        remark=data.get('remark')
    )
    
    db.session.add(notice)
    db.session.commit()
    
    return jsonify(notice.to_dict()), 201

@notices_bp.route('/<int:notice_id>', methods=['PUT'])
@jwt_required()
def update_notice(notice_id):
    notice = Notice.query.get(notice_id)
    if not notice:
        return jsonify({'message': '公告不存在'}), 404
    
    data = request.get_json()
    
    notice.title = data.get('title', notice.title)
    notice.content = data.get('content', notice.content)
    notice.notice_type = data.get('notice_type', notice.notice_type)
    notice.priority = data.get('priority', notice.priority)
    notice.is_top = data.get('is_top', notice.is_top)
    notice.start_date = data.get('start_date', notice.start_date)
    notice.end_date = data.get('end_date', notice.end_date)
    notice.status = data.get('status', notice.status)
    notice.remark = data.get('remark', notice.remark)
    
    db.session.commit()
    
    return jsonify(notice.to_dict())

@notices_bp.route('/<int:notice_id>', methods=['DELETE'])
@jwt_required()
def delete_notice(notice_id):
    notice = Notice.query.get(notice_id)
    if not notice:
        return jsonify({'message': '公告不存在'}), 404
    
    db.session.delete(notice)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
