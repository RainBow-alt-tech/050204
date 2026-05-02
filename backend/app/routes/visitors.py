from datetime import datetime, date, time
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Visitor, Owner, House

visitors_bp = Blueprint('visitors', __name__)

@visitors_bp.route('', methods=['GET'])
@jwt_required()
def get_visitors():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    visitor_name = request.args.get('visitor_name', '')
    status = request.args.get('status', '')
    visit_date = request.args.get('visit_date', '')
    
    query = Visitor.query
    
    if visitor_name:
        query = query.filter(Visitor.visitor_name.contains(visitor_name))
    
    if status:
        query = query.filter_by(status=status)
    
    if visit_date:
        query = query.filter_by(visit_date=visit_date)
    
    pagination = query.order_by(Visitor.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [v.to_dict() for v in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@visitors_bp.route('/<int:visitor_id>', methods=['GET'])
@jwt_required()
def get_visitor(visitor_id):
    visitor = Visitor.query.get(visitor_id)
    if not visitor:
        return jsonify({'message': '访客记录不存在'}), 404
    return jsonify(visitor.to_dict())

@visitors_bp.route('', methods=['POST'])
@jwt_required()
def create_visitor():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    now = datetime.now()
    start_time = data.get('start_time') or now.time().strftime('%H:%M:%S')
    
    visitor = Visitor(
        visitor_name=data.get('visitor_name'),
        phone=data.get('phone'),
        id_card=data.get('id_card'),
        gender=data.get('gender'),
        visitor_count=data.get('visitor_count', 1),
        visit_date=data.get('visit_date') or date.today(),
        start_time=datetime.strptime(start_time, '%H:%M:%S').time() if start_time else now.time(),
        visit_purpose=data.get('visit_purpose'),
        visited_owner_id=data.get('visited_owner_id'),
        visited_owner_name=data.get('visited_owner_name'),
        visited_house_id=data.get('visited_house_id'),
        visited_address=data.get('visited_address'),
        vehicle_license=data.get('vehicle_license'),
        status='visiting',
        register_id=user_id,
        remark=data.get('remark')
    )
    
    db.session.add(visitor)
    db.session.commit()
    
    return jsonify(visitor.to_dict()), 201

@visitors_bp.route('/<int:visitor_id>/checkout', methods=['POST'])
@jwt_required()
def checkout_visitor(visitor_id):
    visitor = Visitor.query.get(visitor_id)
    if not visitor:
        return jsonify({'message': '访客记录不存在'}), 404
    
    if visitor.status == 'left':
        return jsonify({'message': '访客已离开'}), 400
    
    now = datetime.now()
    visitor.status = 'left'
    visitor.end_time = now.time()
    
    db.session.commit()
    
    return jsonify(visitor.to_dict())

@visitors_bp.route('/<int:visitor_id>', methods=['PUT'])
@jwt_required()
def update_visitor(visitor_id):
    visitor = Visitor.query.get(visitor_id)
    if not visitor:
        return jsonify({'message': '访客记录不存在'}), 404
    
    data = request.get_json()
    
    visitor.visitor_name = data.get('visitor_name', visitor.visitor_name)
    visitor.phone = data.get('phone', visitor.phone)
    visitor.id_card = data.get('id_card', visitor.id_card)
    visitor.gender = data.get('gender', visitor.gender)
    visitor.visitor_count = data.get('visitor_count', visitor.visitor_count)
    visitor.visit_purpose = data.get('visit_purpose', visitor.visit_purpose)
    visitor.visited_owner_id = data.get('visited_owner_id', visitor.visited_owner_id)
    visitor.visited_owner_name = data.get('visited_owner_name', visitor.visited_owner_name)
    visitor.visited_house_id = data.get('visited_house_id', visitor.visited_house_id)
    visitor.visited_address = data.get('visited_address', visitor.visited_address)
    visitor.vehicle_license = data.get('vehicle_license', visitor.vehicle_license)
    visitor.remark = data.get('remark', visitor.remark)
    
    db.session.commit()
    
    return jsonify(visitor.to_dict())

@visitors_bp.route('/<int:visitor_id>', methods=['DELETE'])
@jwt_required()
def delete_visitor(visitor_id):
    visitor = Visitor.query.get(visitor_id)
    if not visitor:
        return jsonify({'message': '访客记录不存在'}), 404
    
    db.session.delete(visitor)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
