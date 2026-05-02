from datetime import datetime
from app import db

class Notice(db.Model):
    __tablename__ = 'notices'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    notice_type = db.Column(db.String(20), default='announcement')
    priority = db.Column(db.String(20), default='normal')
    is_top = db.Column(db.Boolean, default=False)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    view_count = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default='published')
    creator_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'notice_type': self.notice_type,
            'priority': self.priority,
            'is_top': self.is_top,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'view_count': self.view_count,
            'status': self.status,
            'creator_id': self.creator_id,
            'creator_name': self.creator.real_name if self.creator else None,
            'remark': self.remark,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
