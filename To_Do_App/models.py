from pydantic import BaseModel  

class Product (BaseModel):
    
    id : int 
    name : str 
    price : float 
    quantity : int 
    desc : str 
    
    
    # def __init__(self, id , name , price , quantity , decs):
    
        