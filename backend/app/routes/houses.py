from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import House, Owner

houses_bp = Blueprint('houses', __name__)

@houses_bp.route('', methods=['GET'])
@jwt_required()
def get_houses():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    building_no = request.args.get('building_no', '')
    status = request.args.get('status', '')
    owner_id = request.args.get('owner_id', type=int)
    
    query = House.query
    
    if building_no:
        query = query.filter(House.building_no.contains(building_no))
    
    if status:
        query = query.filter_by(status=status)
    
    if owner_id:
        query = query.filter_by(owner_id=owner_id)
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [house.to_dict() for house in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@houses_bp.route('/<int:house_id>', methods=['GET'])
@jwt_required()
def get_house(house_id):
    house = House.query.get(house_id)
    if not house:
        return jsonify({'message': '房屋不存在'}), 404
    return jsonify(house.to_dict())

@houses_bp.route('', methods=['POST'])
@jwt_required()
def create_house():
    data = request.get_json()
    
    building_no = data.get('building_no')
    unit_no = data.get('unit_no')
    room_no = data.get('room_no')
    
    if House.query.filter_by(
        building_no=building_no,
        unit_no=unit_no,
        room_no=room_no
    ).first():
        return jsonify({'message': '该房屋已存在'}), 400
    
    house = House(
        building_no=building_no,
        unit_no=unit_no,
        room_no=room_no,
        floor=data.get('floor'),
        area=data.get('area', 0.0),
        house_type=data.get('house_type'),
        status=data.get('status', 'vacant'),
        owner_id=data.get('owner_id'),
        purchase_date=data.get('purchase_date'),
        remark=data.get('remark')
    )
    
    db.session.add(house)
    db.session.commit()
    
    return jsonify(house.to_dict()), 201

@houses_bp.route('/<int:house_id>', methods=['PUT'])
@jwt_required()
def update_house(house_id):
    house = House.query.get(house_id)
    if not house:
        return jsonify({'message': '房屋不存在'}), 404
    
    data = request.get_json()
    
    building_no = data.get('building_no', house.building_no)
    unit_no = data.get('unit_no', house.unit_no)
    room_no = data.get('room_no', house.room_no)
    
    if (building_no != house.building_no or 
        unit_no != house.unit_no or 
        room_no != house.room_no):
        if House.query.filter_by(
            building_no=building_no,
            unit_no=unit_no,
            room_no=room_no
        ).filter(House.id != house_id).first():
            return jsonify({'message': '该房屋已存在'}), 400
    
    house.building_no = building_no
    house.unit_no = unit_no
    house.room_no = room_no
    house.floor = data.get('floor', house.floor)
    house.area = data.get('area', house.area)
    house.house_type = data.get('house_type', house.house_type)
    house.status = data.get('status', house.status)
    house.owner_id = data.get('owner_id', house.owner_id)
    house.purchase_date = data.get('purchase_date', house.purchase_date)
    house.remark = data.get('remark', house.remark)
    
    db.session.commit()
    
    return jsonify(house.to_dict())

@houses_bp.route('/<int:house_id>', methods=['DELETE'])
@jwt_required()
def delete_house(house_id):
    house = House.query.get(house_id)
    if not house:
        return jsonify({'message': '房屋不存在'}), 404
    
    if house.bills:
        return jsonify({'message': '该房屋有关联的账单，无法删除'}), 400
    
    db.session.delete(house)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
