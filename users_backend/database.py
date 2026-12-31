#step 1. this connects to Postgres
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

#import url from .env file
import os
from dotenv import load_dotenv
load_dotenv()
USERS_DATABASE_URL = os.getenv("USERS_DATABASE_URL")

#manages network connection pool to postgresql
engine = create_engine(USERS_DATABASE_URL)

#factory to generate fresh database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Base class that data models/tables will inherit from
class Base(DeclarativeBase):
    pass

#yields database selection
def get_db_users():
    db_users = SessionLocal() #opens a session
    try:
        yield db_users        #lend it to the route
    finally:
        db_users.close()      #close it when request is done




from sqlalchemy import text

if __name__ == "__main__":
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1;"))
            print("\n✅ Database connected successfully! Result:", result.scalar())
    except Exception as e:
        print("\n❌ Connection failed:")
        print(e)
#