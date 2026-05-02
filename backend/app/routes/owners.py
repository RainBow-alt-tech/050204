from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Owner, House, ParkingSpace

owners_bp = Blueprint('owners', __name__)

@owners_bp.route('', methods=['GET'])
@jwt_required()
def get_owners():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    
    query = Owner.query
    
    if search:
        query = query.filter(
            (Owner.name.contains(search)) |
            (Owner.phone.contains(search)) |
            (Owner.id_card.contains(search))
        )
    
    if status:
        query = query.filter_by(status=status)
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [owner.to_dict() for owner in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@owners_bp.route('/<int:owner_id>', methods=['GET'])
@jwt_required()
def get_owner(owner_id):
    owner = Owner.query.get(owner_id)
    if not owner:
        return jsonify({'message': '业主不存在'}), 404
    
    result = owner.to_dict()
    result['houses'] = [h.to_dict() for h in owner.houses]
    result['parking_spaces'] = [p.to_dict() for p in owner.parking_spaces]
    
    return jsonify(result)

@owners_bp.route('', methods=['POST'])
@jwt_required()
def create_owner():
    data = request.get_json()
    
    id_card = data.get('id_card')
    if id_card and Owner.query.filter_by(id_card=id_card).first():
        return jsonify({'message': '身份证号已存在'}), 400
    
    owner = Owner(
        name=data.get('name'),
        gender=data.get('gender'),
        phone=data.get('phone'),
        id_card=id_card,
        email=data.get('email'),
        address=data.get('address'),
        status=data.get('status', 'active'),
        remark=data.get('remark')
    )
    
    db.session.add(owner)
    db.session.commit()
    
    return jsonify(owner.to_dict()), 201

@owners_bp.route('/<int:owner_id>', methods=['PUT'])
@jwt_required()
def update_owner(owner_id):
    owner = Owner.query.get(owner_id)
    if not owner:
        return jsonify({'message': '业主不存在'}), 404
    
    data = request.get_json()
    
    id_card = data.get('id_card')
    if id_card and id_card != owner.id_card:
        if Owner.query.filter_by(id_card=id_card).first():
            return jsonify({'message': '身份证号已存在'}), 400
    
    owner.name = data.get('name', owner.name)
    owner.gender = data.get('gender', owner.gender)
    owner.phone = data.get('phone', owner.phone)
    owner.id_card = id_card or owner.id_card
    owner.email = data.get('email', owner.email)
    owner.address = data.get('address', owner.address)
    owner.status = data.get('status', owner.status)
    owner.remark = data.get('remark', owner.remark)
    
    db.session.commit()
    
    return jsonify(owner.to_dict())

@owners_bp.route('/<int:owner_id>', methods=['DELETE'])
@jwt_required()
def delete_owner(owner_id):
    owner = Owner.query.get(owner_id)
    if not owner:
        return jsonify({'message': '业主不存在'}), 404
    
    if owner.houses or owner.parking_spaces:
        return jsonify({'message': '该业主有关联的房屋或车位，无法删除'}), 400
    
    db.session.delete(owner)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
