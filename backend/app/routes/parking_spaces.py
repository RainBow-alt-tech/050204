from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import ParkingSpace, Owner

parking_spaces_bp = Blueprint('parking_spaces', __name__)

@parking_spaces_bp.route('', methods=['GET'])
@jwt_required()
def get_parking_spaces():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    space_no = request.args.get('space_no', '')
    status = request.args.get('status', '')
    owner_id = request.args.get('owner_id', type=int)
    
    query = ParkingSpace.query
    
    if space_no:
        query = query.filter(ParkingSpace.space_no.contains(space_no))
    
    if status:
        query = query.filter_by(status=status)
    
    if owner_id:
        query = query.filter_by(owner_id=owner_id)
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [space.to_dict() for space in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@parking_spaces_bp.route('/<int:space_id>', methods=['GET'])
@jwt_required()
def get_parking_space(space_id):
    space = ParkingSpace.query.get(space_id)
    if not space:
        return jsonify({'message': '车位不存在'}), 404
    return jsonify(space.to_dict())

@parking_spaces_bp.route('', methods=['POST'])
@jwt_required()
def create_parking_space():
    data = request.get_json()
    
    space_no = data.get('space_no')
    if ParkingSpace.query.filter_by(space_no=space_no).first():
        return jsonify({'message': '该车位号已存在'}), 400
    
    space = ParkingSpace(
        space_no=space_no,
        location=data.get('location'),
        space_type=data.get('space_type', 'indoor'),
        area=data.get('area', 0.0),
        status=data.get('status', 'vacant'),
        owner_id=data.get('owner_id'),
        license_plate=data.get('license_plate'),
        start_date=data.get('start_date'),
        end_date=data.get('end_date'),
        remark=data.get('remark')
    )
    
    db.session.add(space)
    db.session.commit()
    
    return jsonify(space.to_dict()), 201

@parking_spaces_bp.route('/<int:space_id>', methods=['PUT'])
@jwt_required()
def update_parking_space(space_id):
    space = ParkingSpace.query.get(space_id)
    if not space:
        return jsonify({'message': '车位不存在'}), 404
    
    data = request.get_json()
    
    space_no = data.get('space_no', space.space_no)
    if space_no != space.space_no:
        if ParkingSpace.query.filter_by(space_no=space_no).filter(ParkingSpace.id != space_id).first():
            return jsonify({'message': '该车位号已存在'}), 400
    
    space.space_no = space_no
    space.location = data.get('location', space.location)
    space.space_type = data.get('space_type', space.space_type)
    space.area = data.get('area', space.area)
    space.status = data.get('status', space.status)
    space.owner_id = data.get('owner_id', space.owner_id)
    space.license_plate = data.get('license_plate', space.license_plate)
    space.start_date = data.get('start_date', space.start_date)
    space.end_date = data.get('end_date', space.end_date)
    space.remark = data.get('remark', space.remark)
    
    db.session.commit()
    
    return jsonify(space.to_dict())

@parking_spaces_bp.route('/<int:space_id>', methods=['DELETE'])
@jwt_required()
def delete_parking_space(space_id):
    space = ParkingSpace.query.get(space_id)
    if not space:
        return jsonify({'message': '车位不存在'}), 404
    
    if space.bills:
        return jsonify({'message': '该车有关联的账单，无法删除'}), 400
    
    db.session.delete(space)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
