from fastapi import FastAPI , Depends 
from fastapi.middleware.cors import CORSMiddleware  
import DataBase_Models
from models import Product
from DataBase import session , engine 
from sqlalchemy.orm import Session

app = FastAPI() 

app.add_middleware(
    CORSMiddleware , 
    allow_origins= ["http://localhost:3000"],
    allow_methods= ["*"]
)

DataBase_Models.base.metadata.create_all(bind=engine)

@app.get("/")
def call() :
    return "Hello World!!.."

products = [
    Product(id= 1 , name = "Laptop" , price = 1000.50 , quantity = 5 , desc = "new"),
    Product(id= 2 , name = "phone" , price = 500.50 , quantity = 3 , desc = "old"),
    Product(id= 10 , name = "Mixer" , price = 100.50 , quantity = 13 , desc = "mid-range"),
    Product(id= 14 , name = "TV" , price = 800.80 , quantity = 15 , desc = "Brand_New")
]

def get_db() :
    db = session()
    try:
        yield db 
    finally: 
        db.close()

def init__db() :
    db = session()
    count = db.query(DataBase_Models.Product).count
    if count == 0 :
        for product in products :
            db.add(DataBase_Models.Product(**product.model_dump()))
        
    db.commit()
    
init__db()


@app.get("/Allproducts")
def all_products(db: Session = Depends (get_db) ): # type: ignore
    db_products = db.query(DataBase_Models.Product).all()
    # db.query()    
    return db_products

@app.get("/products/{id}")
def display_products(id : int , db: Session = Depends (get_db)) :
    db_product = db.query(DataBase_Models.Product).filter(DataBase_Models.Product.id == id ).first()
    print("The Product:" , db_product)
    if db_product:
        return db_product
    return "Product Not Found..."

@app.post("/products")
def add_product(product: Product , db: Session = Depends (get_db) ) :
    db.add(DataBase_Models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: Product , db: Session = Depends (get_db)):
    db_product = db.query(DataBase_Models.Product).filter(DataBase_Models.Product.id == id ).first()
    print("Received ID:", id)
    if db_product :
        db_product.name = product.name
        db_product.desc = product.desc
        db_product.price = product.price
        db_product.quantity= product.quantity
        db.commit()
        return "Product Changed Succesfully"

    # for i in range(len(products)):
    #     print("List ID:", products[i].id)

    #     if products[i].id == id:
    #         products[i] = product
    else:
        return "The Product Did'nt Change..."

@app.delete("/products/{id}") 
def delete_prodcut(id : int , db: Session = Depends (get_db) ) :
     db_product = db.query(DataBase_Models.Product).filter(DataBase_Models.Product.id == id ).first()
     print("Deleted-ID:" , db_product)    
     if db_product:
        db.delete(db_product)
        db.commit()
        return "Deleted SuccessFullyyy...."
     else:
         return "Not Deleted!!"
        
    # for j in range(len(products)) :
    #     print("Recived ID:" , id)
    #     if products[j].id == id :
    #         print("List ID :", products[j].id)
    #         del products[j]
    #         return "Deleted..."
    # return "Not Deleted.."
    