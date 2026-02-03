from fastapi import FastAPI
from models import Product

app = FastAPI()


# product data objects will be here
products = [
    Product(
        id=1, name="Logitech Mouse", description="Gaming Mouse", price=2999, quantity=50
    ),
    Product(
        id=2,
        name="Razer Mouse",
        description="Gaming Shapatar Mouse",
        price=3999,
        quantity=14,
    ),
    Product(
        id=3,
        name="HP KeyBoard",
        description="Mechanical Keyboard",
        price=4999,
        quantity=12,
    ),
]


@app.get("/")
def greet():
    return "Hello World"


@app.get("/products")
def fetch_products():
    return products


@app.get("/product/{id}")
def fetch_product_by_id(id: int):
    for product in products:
        if id == product.id:
            return {"Product": product, "success": True}
    return {"message": "Product Not Found", "success": False}


@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return {"message": "PRODUCT HAS BEEN ADDED"}
