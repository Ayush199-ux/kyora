from sqlalchemy import text

from app.database.session import SessionLocal

session = SessionLocal()

try:
    result = session.execute(text("SELECT version();"))

    print("\n✅ Connected Successfully!\n")
    print(result.scalar())

except Exception as e:
    print("\n❌ Connection Failed!\n")
    print(e)

finally:
    session.close()