from datetime import datetime
from app import db

class WorkOrder(db.Model):
    __tablename__ = 'work_orders'
    
    id = db.Column(db.Integer, primary_key=True)
    order_no = db.Column(db.String(50), unique=True, nullable=False)
    order_type = db.Column(db.String(20), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    owner_id = db.Column(db.Integer, db.ForeignKey('owners.id'))
    owner_name = db.Column(db.String(50))
    contact_phone = db.Column(db.String(20))
    house_id = db.Column(db.Integer, db.ForeignKey('houses.id'))
    location = db.Column(db.String(100))
    priority = db.Column(db.String(20), default='normal')
    status = db.Column(db.String(20), default='pending')
    handler_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    assigned_at = db.Column(db.DateTime)
    started_at = db.Column(db.DateTime)
    completed_at = db.Column(db.DateTime)
    cost = db.Column(db.Float, default=0.0)
    result = db.Column(db.Text)
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'order_no': self.order_no,
            'order_type': self.order_type,
            'title': self.title,
            'description': self.description,
            'owner_id': self.owner_id,
            'owner_name': self.owner_name or (self.owner.name if self.owner else None),
            'contact_phone': self.contact_phone,
            'house_id': self.house_id,
            'house_address': self.house.full_address if self.house else None,
            'location': self.location,
            'priority': self.priority,
            'status': self.status,
            'handler_id': self.handler_id,
            'handler_name': self.handler.real_name if self.handler else None,
            'assigned_at': self.assigned_at.isoformat() if self.assigned_at else None,
            'started_at': self.started_at.isoformat() if self.started_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'cost': self.cost,
            'result': self.result,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
