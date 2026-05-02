from app import create_app, db
from app.models import User, Role

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Role': Role}

@app.cli.command('init-db')
def init_db():
    db.create_all()
    print('数据库表创建成功！')

@app.cli.command('init-data')
def init_data():
    admin_role = Role.query.filter_by(name='admin').first()
    if not admin_role:
        admin_role = Role(name='admin', description='系统管理员')
        db.session.add(admin_role)
    
    user_role = Role.query.filter_by(name='user').first()
    if not user_role:
        user_role = Role(name='user', description='普通用户')
        db.session.add(user_role)
    
    viewer_role = Role.query.filter_by(name='viewer').first()
    if not viewer_role:
        viewer_role = Role(name='viewer', description='只读用户')
        db.session.add(viewer_role)
    
    db.session.commit()
    
    admin_user = User.query.filter_by(username='admin').first()
    if not admin_user:
        admin_user = User(
            username='admin',
            real_name='系统管理员',
            phone='13800138000',
            email='admin@example.com',
            role_id=admin_role.id,
            status='active'
        )
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.commit()
        print('默认管理员账号创建成功！')
        print('用户名: admin')
        print('密码: admin123')
    else:
        print('默认管理员账号已存在！')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
