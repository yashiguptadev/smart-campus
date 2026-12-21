from getpass import getpass

from app import app
from extensions import db
from models import User

with app.app_context():
    print("Database:", db.engine.url.host or "LOCAL FILE (not Neon)")
    for user in User.query.all():
        new = getpass(f"New password for {user.email} ({user.role}), Enter to skip: ")
        if new:
            user.set_password(new)
            print("  changed")
    db.session.commit()
    print("Saved.")