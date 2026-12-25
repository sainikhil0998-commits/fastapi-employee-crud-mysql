from sqlalchemy.orm import  declarative_base, sessionmaker
from sqlalchemy import create_engine
database_url = "mysql+pymysql://root:Change%4012@localhost:3306/agen"
engine = create_engine(database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()