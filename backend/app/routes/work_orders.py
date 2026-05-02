from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import WorkOrder, Owner, House, User

work_orders_bp = Blueprint('work_orders', __name__)

def generate_order_no():
    today = datetime.now()
    prefix = 'WO' + today.strftime('%Y%m%d')
    last_order = WorkOrder.query.filter(WorkOrder.order_no.like(prefix + '%')).order_by(WorkOrder.order_no.desc()).first()
    if last_order:
        seq = int(last_order.order_no[-4:]) + 1
    else:
        seq = 1
    return prefix + str(seq).zfill(4)

@work_orders_bp.route('', methods=['GET'])
@jwt_required()
def get_work_orders():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    order_type = request.args.get('order_type', '')
    status = request.args.get('status', '')
    priority = request.args.get('priority', '')
    handler_id = request.args.get('handler_id', type=int)
    
    query = WorkOrder.query
    
    if order_type:
        query = query.filter_by(order_type=order_type)
    
    if status:
        query = query.filter_by(status=status)
    
    if priority:
        query = query.filter_by(priority=priority)
    
    if handler_id:
        query = query.filter_by(handler_id=handler_id)
    
    pagination = query.order_by(WorkOrder.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [order.to_dict() for order in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@work_orders_bp.route('/<int:order_id>', methods=['GET'])
@jwt_required()
def get_work_order(order_id):
    order = WorkOrder.query.get(order_id)
    if not order:
        return jsonify({'message': '工单不存在'}), 404
    return jsonify(order.to_dict())

@work_orders_bp.route('', methods=['POST'])
@jwt_required()
def create_work_order():
    data = request.get_json()
    
    order = WorkOrder(
        order_no=generate_order_no(),
        order_type=data.get('order_type'),
        title=data.get('title'),
        description=data.get('description'),
        owner_id=data.get('owner_id'),
        owner_name=data.get('owner_name'),
        contact_phone=data.get('contact_phone'),
        house_id=data.get('house_id'),
        location=data.get('location'),
        priority=data.get('priority', 'normal'),
        status='pending',
        remark=data.get('remark')
    )
    
    db.session.add(order)
    db.session.commit()
    
    return jsonify(order.to_dict()), 201

@work_orders_bp.route('/<int:order_id>/assign', methods=['POST'])
@jwt_required()
def assign_work_order(order_id):
    order = WorkOrder.query.get(order_id)
    if not order:
        return jsonify({'message': '工单不存在'}), 404
    
    if order.status not in ['pending']:
        return jsonify({'message': '只能分配待处理的工单'}), 400
    
    data = request.get_json()
    handler_id = data.get('handler_id')
    
    if not handler_id:
        return jsonify({'message': '请指定处理人'}), 400
    
    order.handler_id = handler_id
    order.status = 'assigned'
    order.assigned_at = datetime.now()
    
    db.session.commit()
    
    return jsonify(order.to_dict())

@work_orders_bp.route('/<int:order_id>/start', methods=['POST'])
@jwt_required()
def start_work_order(order_id):
    order = WorkOrder.query.get(order_id)
    if not order:
        return jsonify({'message': '工单不存在'}), 404
    
    if order.status not in ['assigned']:
        return jsonify({'message': '只能开始已分配的工单'}), 400
    
    order.status = 'processing'
    order.started_at = datetime.now()
    
    db.session.commit()
    
    return jsonify(order.to_dict())

@work_orders_bp.route('/<int:order_id>/complete', methods=['POST'])
@jwt_required()
def complete_work_order(order_id):
    order = WorkOrder.query.get(order_id)
    if not order:
        return jsonify({'message': '工单不存在'}), 404
    
    if order.status not in ['processing']:
        return jsonify({'message': '只能完成处理中的工单'}), 400
    
    data = request.get_json()
    
    order.status = 'completed'
    order.completed_at = datetime.now()
    order.cost = data.get('cost', 0.0)
    order.result = data.get('result')
    
    db.session.commit()
    
    return jsonify(order.to_dict())

@work_orders_bp.route('/<int:order_id>', methods=['PUT'])
@jwt_required()
def update_work_order(order_id):
    order = WorkOrder.query.get(order_id)
    if not order:
        return jsonify({'message': '工单不存在'}), 404
    
    data = request.get_json()
    
    order.title = data.get('title', order.title)
    order.description = data.get('description', order.description)
    order.contact_phone = data.get('contact_phone', order.contact_phone)
    order.priority = data.get('priority', order.priority)
    order.remark = data.get('remark', order.remark)
    
    db.session.commit()
    
    return jsonify(order.to_dict())

@work_orders_bp.route('/<int:order_id>', methods=['DELETE'])
@jwt_required()
def delete_work_order(order_id):
    order = WorkOrder.query.get(order_id)
    if not order:
        return jsonify({'message': '工单不存在'}), 404
    
    db.session.delete(order)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
