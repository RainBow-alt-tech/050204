from datetime import datetime, date, timedelta
from sqlalchemy import func, case
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Owner, House, ParkingSpace, Bill, WorkOrder, Notice, Visitor

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/summary', methods=['GET'])
@jwt_required()
def get_summary():
    today = date.today()
    
    owner_count = Owner.query.filter_by(status='active').count()
    house_count = House.query.count()
    occupied_house_count = House.query.filter_by(status='occupied').count()
    parking_count = ParkingSpace.query.count()
    occupied_parking_count = ParkingSpace.query.filter_by(status='occupied').count()
    
    pending_bills = Bill.query.filter_by(status='pending').count()
    partial_bills = Bill.query.filter_by(status='partial').count()
    paid_bills = Bill.query.filter_by(status='paid').count()
    
    total_amount = db.session.query(func.sum(Bill.amount)).scalar() or 0
    total_paid = db.session.query(func.sum(Bill.paid_amount)).scalar() or 0
    
    pending_orders = WorkOrder.query.filter_by(status='pending').count()
    processing_orders = WorkOrder.query.filter_by(status='processing').count()
    completed_orders = WorkOrder.query.filter_by(status='completed').count()
    
    visiting_count = Visitor.query.filter_by(status='visiting').count()
    today_visitors = Visitor.query.filter_by(visit_date=today).count()
    
    return jsonify({
        'owner': {
            'total': owner_count
        },
        'house': {
            'total': house_count,
            'occupied': occupied_house_count,
            'vacant': house_count - occupied_house_count
        },
        'parking': {
            'total': parking_count,
            'occupied': occupied_parking_count,
            'vacant': parking_count - occupied_parking_count
        },
        'bill': {
            'pending': pending_bills,
            'partial': partial_bills,
            'paid': paid_bills,
            'total_amount': round(total_amount, 2),
            'total_paid': round(total_paid, 2),
            'total_unpaid': round(total_amount - total_paid, 2)
        },
        'work_order': {
            'pending': pending_orders,
            'processing': processing_orders,
            'completed': completed_orders
        },
        'visitor': {
            'visiting': visiting_count,
            'today': today_visitors
        }
    })

@dashboard_bp.route('/bill-stats', methods=['GET'])
@jwt_required()
def get_bill_stats():
    months = []
    for i in range(6):
        d = date.today() - timedelta(days=i*30)
        month = d.strftime('%Y-%m')
        months.append(month)
    months = sorted(set(months))
    
    result = []
    for month in months:
        bills = Bill.query.filter_by(billing_month=month).all()
        total_amount = sum(b.amount for b in bills)
        total_paid = sum(b.paid_amount for b in bills)
        result.append({
            'month': month,
            'total_amount': round(total_amount, 2),
            'total_paid': round(total_paid, 2)
        })
    
    return jsonify(result)

@dashboard_bp.route('/order-stats', methods=['GET'])
@jwt_required()
def get_order_stats():
    stats = db.session.query(
        WorkOrder.order_type,
        func.count(WorkOrder.id).label('total'),
        func.sum(case((WorkOrder.status == 'completed', 1), else_=0)).label('completed')
    ).group_by(WorkOrder.order_type).all()
    
    return jsonify([{
        'type': s.order_type,
        'total': s.total,
        'completed': s.completed
    } for s in stats])

@dashboard_bp.route('/recent-notices', methods=['GET'])
@jwt_required()
def get_recent_notices():
    notices = Notice.query.filter_by(status='published').order_by(
        Notice.is_top.desc(),
        Notice.created_at.desc()
    ).limit(5).all()
    
    return jsonify([n.to_dict() for n in notices])

@dashboard_bp.route('/recent-orders', methods=['GET'])
@jwt_required()
def get_recent_orders():
    orders = WorkOrder.query.order_by(WorkOrder.created_at.desc()).limit(10).all()
    
    return jsonify([o.to_dict() for o in orders])

@dashboard_bp.route('/recent-visitors', methods=['GET'])
@jwt_required()
def get_recent_visitors():
    visitors = Visitor.query.order_by(Visitor.created_at.desc()).limit(10).all()
    
    return jsonify([v.to_dict() for v in visitors])
