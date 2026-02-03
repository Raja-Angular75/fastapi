import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from dotenv import load_dotenv

load_dotenv()

DB_USER=os.getenv("DB_USER")

DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_NAME=os.getenv("DB_NAME")
DB_Host=os.getenv("DB_Host")
DB_DRIVER=os.getenv("DB_DRIVER")

if not all([DB_USER,DB_PASSWORD,DB_NAME,DB_Host,DB_DRIVER]):
    raise Exception("Database environment variables are not set properly")

DATABASE_URL = (
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_Host}/{DB_NAME}"
    f"?driver={DB_DRIVER.replace(' ', '+')}"
)

engine=create_engine(DATABASE_URL,echo=True)
SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)
Base=declarative_base()



