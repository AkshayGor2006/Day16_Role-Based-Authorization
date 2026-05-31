from database import Base, SessionLocal, engine
from models import User
from auth import hash_password

Base.metadata.create_all(bind=engine)

db = SessionLocal()

username = "admin"
email = "admin@example.com"
password = "admin123"

existing_admin = db.query(User).filter(User.username == username).first()

if existing_admin:
    print("Admin user already exists")
else:
    admin_user = User(
        username=username,
        email=email,
        hashed_password=hash_password(password),
        role="admin"
    )

    db.add(admin_user)
    db.commit()

    print("Admin user created")

db.close()