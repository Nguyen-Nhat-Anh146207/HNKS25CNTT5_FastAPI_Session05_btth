from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]


class CreatProduct(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)

@app.get("/products")
def get_product():
    return {
        "message": "Hiển thị danh sách",
        "data": products
    }
    
@app.post("/products", status_code=201)
def post_product(new_product: CreatProduct):
    product = new_product.model_dump()
    product["id"] = len(products) + 1
    products.append(product)
    return product

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {
                "messsage": "Đã xóa thành công"
            }
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
