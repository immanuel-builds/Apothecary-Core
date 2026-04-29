"""
Migration Script — Add 'preferences' column to User table
"""
from app import create_app, db
from sqlalchemy import text

def migrate():
    app = create_app()
    with app.app_context():
        print("Migrating database...")
        try:
            # Check if column exists by trying to select it
            db.session.execute(text("SELECT preferences FROM user LIMIT 1"))
            print("Column 'preferences' already exists.")
        except Exception:
            print("Adding 'preferences' column to 'user' table...")
            try:
                db.session.execute(text("ALTER TABLE user ADD COLUMN preferences TEXT"))
                db.session.commit()
                print("Migration successful.")
            except Exception as e:
                print(f"Migration failed: {e}")

if __name__ == '__main__':
    migrate()
