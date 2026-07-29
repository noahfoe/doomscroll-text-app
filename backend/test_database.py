from app.db.database import SessionLocal
from sqlalchemy import text

with SessionLocal() as session:
    result = session.execute(text("SELECT 1"))
    print(result.scalar_one())
