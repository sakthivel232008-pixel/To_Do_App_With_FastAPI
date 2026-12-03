from sqlalchemy import  create_engine
from sqlalchemy.orm import sessionmaker
from urllib.parse import quote_plus


password = "Sakthi@2008"
db_url =   f"mysql+pymysql://root:{quote_plus(password)}@localhost:3306/fastapi_db"

    
engine = create_engine(db_url)
session = sessionmaker(autoflush= False , autocommit = False , bind=engine)