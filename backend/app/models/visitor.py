from datetime import datetime, date
from app import db

class Visitor(db.Model):
    __tablename__ = 'visitors'
    
    id = db.Column(db.Integer, primary_key=True)
    visitor_name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20))
    id_card = db.Column(db.String(20))
    gender = db.Column(db.String(10))
    visitor_count = db.Column(db.Integer, default=1)
    visit_date = db.Column(db.Date, default=date.today)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    visit_purpose = db.Column(db.String(100))
    visited_owner_id = db.Column(db.Integer, db.ForeignKey('owners.id'))
    visited_owner_name = db.Column(db.String(50))
    visited_house_id = db.Column(db.Integer, db.ForeignKey('houses.id'))
    visited_address = db.Column(db.String(200))
    vehicle_license = db.Column(db.String(20))
    status = db.Column(db.String(20), default='visiting')
    remark = db.Column(db.Text)
    register_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'visitor_name': self.visitor_name,
            'phone': self.phone,
            'id_card': self.id_card,
            'gender': self.gender,
            'visitor_count': self.visitor_count,
            'visit_date': self.visit_date.isoformat() if self.visit_date else None,
            'start_time': str(self.start_time) if self.start_time else None,
            'end_time': str(self.end_time) if self.end_time else None,
            'visit_purpose': self.visit_purpose,
            'visited_owner_id': self.visited_owner_id,
            'visited_owner_name': self.visited_owner_name,
            'visited_house_id': self.visited_house_id,
            'visited_address': self.visited_address,
            'vehicle_license': self.vehicle_license,
            'status': self.status,
            'remark': self.remark,
            'register_id': self.register_id,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
