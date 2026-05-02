from datetime import datetime
from app import db

class ParkingSpace(db.Model):
    __tablename__ = 'parking_spaces'
    
    id = db.Column(db.Integer, primary_key=True)
    space_no = db.Column(db.String(50), unique=True, nullable=False)
    location = db.Column(db.String(100))
    space_type = db.Column(db.String(20), default='indoor')
    area = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='vacant')
    owner_id = db.Column(db.Integer, db.ForeignKey('owners.id'))
    license_plate = db.Column(db.String(20))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    bills = db.relationship('Bill', backref='parking_space', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'space_no': self.space_no,
            'location': self.location,
            'space_type': self.space_type,
            'area': self.area,
            'status': self.status,
            'owner_id': self.owner_id,
            'owner_name': self.owner.name if self.owner else None,
            'license_plate': self.license_plate,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
