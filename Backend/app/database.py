from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://expense_tracker_bp7j_user:7sJEjFy59yaq7ao3K3NjHfMRM84dXzEh@dpg-d99kcfrtqb8s73anhhgg-a.singapore-postgres.render.com/expense_tracker_bp7j"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
