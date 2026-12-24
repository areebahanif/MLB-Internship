
from app.database import SessionLocal
from app.models import User
from app.auth import hash_password


db = SessionLocal()

try:
    username = input("Admin username: ")
    email = input("Admin email: ")
    password = input("Admin password: ")

    existing_user = db.query(User).filter(
        (User.email == email) |
        (User.username == username)
    ).first()

    if existing_user:
        print("User with this email or username already exists.")

    else:
        admin = User(
            username=username,
            email=email,
            hashed_password=hash_password(password),
            role="admin"
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully!")

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()
