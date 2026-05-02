from datetime import datetime
from app import db

class Owner(db.Model):
    __tablename__ = 'owners'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(10))
    phone = db.Column(db.String(20), nullable=False)
    id_card = db.Column(db.String(20), unique=True)
    email = db.Column(db.String(100))
    address = db.Column(db.String(200))
    status = db.Column(db.String(20), default='active')
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    houses = db.relationship('House', backref='owner', lazy=True)
    parking_spaces = db.relationship('ParkingSpace', backref='owner', lazy=True)
    bills = db.relationship('Bill', backref='owner', lazy=True)
    work_orders = db.relationship('WorkOrder', backref='creator_owner', lazy=True, foreign_keys='WorkOrder.owner_id')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'gender': self.gender,
            'phone': self.phone,
            'id_card': self.id_card,
            'email': self.email,
            'address': self.address,
            'status': self.status,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'house_count': len(self.houses) if self.houses else 0,
            'parking_count': len(self.parking_spaces) if self.parking_spaces else 0
        }
