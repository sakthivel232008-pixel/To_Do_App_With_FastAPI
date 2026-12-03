from sqlalchemy import Column ,  Integer , Float , String 
from sqlalchemy.ext.declarative import declarative_base 

base = declarative_base() 


class Product (base):
    
    __tablename__ = "Products"
    
    id =    Column(Integer , primary_key= True , index=True)
    name =  Column (String(100))
    price =  Column(Float)
    quantity =  Column (Integer)
    desc =   Column (String(200))