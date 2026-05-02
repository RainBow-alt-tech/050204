from datetime import datetime
from app import db

class House(db.Model):
    __tablename__ = 'houses'
    
    id = db.Column(db.Integer, primary_key=True)
    building_no = db.Column(db.String(20), nullable=False)
    unit_no = db.Column(db.String(20), nullable=False)
    room_no = db.Column(db.String(20), nullable=False)
    floor = db.Column(db.Integer)
    area = db.Column(db.Float, default=0.0)
    house_type = db.Column(db.String(50))
    status = db.Column(db.String(20), default='vacant')
    owner_id = db.Column(db.Integer, db.ForeignKey('owners.id'))
    purchase_date = db.Column(db.Date)
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    bills = db.relationship('Bill', backref='house', lazy=True)
    
    __table_args__ = (db.UniqueConstraint('building_no', 'unit_no', 'room_no', name='_building_unit_room_uc'),)
    
    def to_dict(self):
        return {
            'id': self.id,
            'building_no': self.building_no,
            'unit_no': self.unit_no,
            'room_no': self.room_no,
            'full_address': f'{self.building_no}栋{self.unit_no}单元{self.room_no}室',
            'floor': self.floor,
            'area': self.area,
            'house_type': self.house_type,
            'status': self.status,
            'owner_id': self.owner_id,
            'owner_name': self.owner.name if self.owner else None,
            'purchase_date': self.purchase_date.isoformat() if self.purchase_date else None,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
