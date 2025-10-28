import os
from app.database import init_db, SessionLocal
from app.crud import create_admin
init_db()
db = SessionLocal()
username = os.getenv('INITIAL_ADMIN_USERNAME', 'admin')
password = os.getenv('INITIAL_ADMIN_PASSWORD', 'adminpass')
create_admin(db, username, password, is_super=True)
print('Created admin', username)
