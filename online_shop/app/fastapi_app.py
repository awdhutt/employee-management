from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from fastapi.staticfiles import StaticFiles
from .repo import list_products, get_product, create_product, update_product, delete_product, create_order

app = FastAPI(title="Online Shop API", version="1.0")
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")

class ProductCreate(BaseModel):
    name: str
    price: float = Field(..., ge=0)
    stock: int = Field(..., ge=0)

class ProductUpdate(BaseModel):
    name: str
    price: float = Field(..., ge=0)
    stock: int = Field(..., ge=0)

class OrderItem(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)

class OrderCreate(BaseModel):
    customer_name: str
    items: List[OrderItem]

@app.get("/products")
def api_list_products():
    return [p.__dict__ for p in list_products()]

@app.post("/products", status_code=201)
def api_create_product(data: ProductCreate):
    return create_product(data.name, data.price, data.stock).__dict__

@app.put("/products/{product_id}")
def api_update_product(product_id: int, data: ProductUpdate):
    p = update_product(product_id, data.name, data.price, data.stock)
    if not p: raise HTTPException(404, "Not found")
    return p.__dict__

@app.delete("/products/{product_id}")
def api_delete_product(product_id: int):
    ok = delete_product(product_id)
    if not ok: raise HTTPException(404, "Not found")
    return {"deleted": True}

@app.post("/checkout")
def api_checkout(order: OrderCreate):
    items = [(i.product_id, i.quantity) for i in order.items]
    try:
        order_id = create_order(order.customer_name, items)
        return {"order_id": order_id, "status": "success"}
    except ValueError as e:
        raise HTTPException(400, str(e))
