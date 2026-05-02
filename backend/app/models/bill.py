from datetime import datetime, date
from app import db

class Bill(db.Model):
    __tablename__ = 'bills'
    
    id = db.Column(db.Integer, primary_key=True)
    bill_no = db.Column(db.String(50), unique=True, nullable=False)
    bill_type = db.Column(db.String(20), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey('owners.id'))
    house_id = db.Column(db.Integer, db.ForeignKey('houses.id'))
    parking_space_id = db.Column(db.Integer, db.ForeignKey('parking_spaces.id'))
    billing_month = db.Column(db.String(10), nullable=False)
    amount = db.Column(db.Float, nullable=False, default=0.0)
    paid_amount = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='pending')
    due_date = db.Column(db.Date)
    paid_date = db.Column(db.Date)
    payment_method = db.Column(db.String(50))
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    payments = db.relationship('Payment', backref='bill', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'bill_no': self.bill_no,
            'bill_type': self.bill_type,
            'owner_id': self.owner_id,
            'owner_name': self.owner.name if self.owner else None,
            'house_id': self.house_id,
            'house_address': self.house.full_address if self.house else None,
            'parking_space_id': self.parking_space_id,
            'parking_no': self.parking_space.space_no if self.parking_space else None,
            'billing_month': self.billing_month,
            'amount': self.amount,
            'paid_amount': self.paid_amount,
            'unpaid_amount': round(self.amount - self.paid_amount, 2),
            'status': self.status,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'paid_date': self.paid_date.isoformat() if self.paid_date else None,
            'payment_method': self.payment_method,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Payment(db.Model):
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    payment_no = db.Column(db.String(50), unique=True, nullable=False)
    bill_id = db.Column(db.Integer, db.ForeignKey('bills.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False, default=0.0)
    payment_method = db.Column(db.String(50), default='cash')
    payment_date = db.Column(db.Date, default=date.today)
    operator_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'payment_no': self.payment_no,
            'bill_id': self.bill_id,
            'bill_no': self.bill.bill_no if self.bill else None,
            'amount': self.amount,
            'payment_method': self.payment_method,
            'payment_date': self.payment_date.isoformat() if self.payment_date else None,
            'operator_id': self.operator_id,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
