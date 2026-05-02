from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Bill, Payment, Owner, House, ParkingSpace

bills_bp = Blueprint('bills', __name__)

def generate_bill_no():
    today = datetime.now()
    prefix = 'BL' + today.strftime('%Y%m%d')
    last_bill = Bill.query.filter(Bill.bill_no.like(prefix + '%')).order_by(Bill.bill_no.desc()).first()
    if last_bill:
        seq = int(last_bill.bill_no[-4:]) + 1
    else:
        seq = 1
    return prefix + str(seq).zfill(4)

@bills_bp.route('', methods=['GET'])
@jwt_required()
def get_bills():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    bill_type = request.args.get('bill_type', '')
    status = request.args.get('status', '')
    billing_month = request.args.get('billing_month', '')
    owner_id = request.args.get('owner_id', type=int)
    
    query = Bill.query
    
    if bill_type:
        query = query.filter_by(bill_type=bill_type)
    
    if status:
        query = query.filter_by(status=status)
    
    if billing_month:
        query = query.filter_by(billing_month=billing_month)
    
    if owner_id:
        query = query.filter_by(owner_id=owner_id)
    
    pagination = query.order_by(Bill.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'items': [bill.to_dict() for bill in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    })

@bills_bp.route('/<int:bill_id>', methods=['GET'])
@jwt_required()
def get_bill(bill_id):
    bill = Bill.query.get(bill_id)
    if not bill:
        return jsonify({'message': '账单不存在'}), 404
    
    result = bill.to_dict()
    result['payments'] = [p.to_dict() for p in bill.payments]
    
    return jsonify(result)

@bills_bp.route('', methods=['POST'])
@jwt_required()
def create_bill():
    data = request.get_json()
    
    bill = Bill(
        bill_no=generate_bill_no(),
        bill_type=data.get('bill_type'),
        owner_id=data.get('owner_id'),
        house_id=data.get('house_id'),
        parking_space_id=data.get('parking_space_id'),
        billing_month=data.get('billing_month'),
        amount=data.get('amount', 0.0),
        paid_amount=0.0,
        status='pending',
        due_date=data.get('due_date'),
        remark=data.get('remark')
    )
    
    db.session.add(bill)
    db.session.commit()
    
    return jsonify(bill.to_dict()), 201

@bills_bp.route('/<int:bill_id>/pay', methods=['POST'])
@jwt_required()
def pay_bill(bill_id):
    user_id = get_jwt_identity()
    bill = Bill.query.get(bill_id)
    
    if not bill:
        return jsonify({'message': '账单不存在'}), 404
    
    if bill.status == 'paid':
        return jsonify({'message': '账单已支付'}), 400
    
    data = request.get_json()
    payment_amount = data.get('amount', bill.amount - bill.paid_amount)
    
    if payment_amount <= 0:
        return jsonify({'message': '支付金额必须大于0'}), 400
    
    if payment_amount > (bill.amount - bill.paid_amount):
        return jsonify({'message': '支付金额不能超过待付金额'}), 400
    
    today = datetime.now().strftime('%Y%m%d')
    prefix = 'PY' + today
    last_payment = Payment.query.filter(Payment.payment_no.like(prefix + '%')).order_by(Payment.payment_no.desc()).first()
    if last_payment:
        seq = int(last_payment.payment_no[-4:]) + 1
    else:
        seq = 1
    payment_no = prefix + str(seq).zfill(4)
    
    payment = Payment(
        payment_no=payment_no,
        bill_id=bill.id,
        amount=payment_amount,
        payment_method=data.get('payment_method', 'cash'),
        operator_id=user_id,
        remark=data.get('remark')
    )
    
    bill.paid_amount += payment_amount
    if bill.paid_amount >= bill.amount:
        bill.status = 'paid'
        bill.paid_date = datetime.now().date()
    elif bill.paid_amount > 0:
        bill.status = 'partial'
    
    db.session.add(payment)
    db.session.commit()
    
    return jsonify(bill.to_dict())

@bills_bp.route('/generate', methods=['POST'])
@jwt_required()
def generate_bills():
    data = request.get_json()
    billing_month = data.get('billing_month')
    bill_type = data.get('bill_type')
    
    if not billing_month or not bill_type:
        return jsonify({'message': '缺少必要参数'}), 400
    
    existing = Bill.query.filter_by(
        billing_month=billing_month,
        bill_type=bill_type
    ).first()
    
    if existing:
        return jsonify({'message': '该月份该类型账单已生成'}), 400
    
    if bill_type == 'property':
        houses = House.query.filter_by(status='occupied').all()
        for house in houses:
            if house.area > 0:
                bill = Bill(
                    bill_no=generate_bill_no(),
                    bill_type='property',
                    owner_id=house.owner_id,
                    house_id=house.id,
                    billing_month=billing_month,
                    amount=house.area * 2.0,
                    status='pending'
                )
                db.session.add(bill)
    
    elif bill_type == 'parking':
        spaces = ParkingSpace.query.filter_by(status='occupied').all()
        for space in spaces:
            bill = Bill(
                bill_no=generate_bill_no(),
                bill_type='parking',
                owner_id=space.owner_id,
                parking_space_id=space.id,
                billing_month=billing_month,
                amount=150.0,
                status='pending'
            )
            db.session.add(bill)
    
    db.session.commit()
    
    return jsonify({'message': '账单生成成功'})

@bills_bp.route('/<int:bill_id>', methods=['DELETE'])
@jwt_required()
def delete_bill(bill_id):
    bill = Bill.query.get(bill_id)
    if not bill:
        return jsonify({'message': '账单不存在'}), 404
    
    if bill.payments:
        return jsonify({'message': '该账单已有支付记录，无法删除'}), 400
    
    db.session.delete(bill)
    db.session.commit()
    
    return jsonify({'message': '删除成功'})
