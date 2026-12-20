from fastapi import APIRouter, HTTPException, Query

from models import Product, ProductUpdate
from repositories.products import (
    create_product_in_db,
    delete_product_in_db,
    get_all_products,
    get_product_by_id,
    search_products_by_price,
    update_product_in_db,
)

router = APIRouter()

@router.post("/products", status_code=201)
def create_product(product: Product):
    return create_product_in_db(product.name, product.price)


@router.get("/products")
def get_products():
    return get_all_products()


@router.get("/products/{product_id}")
def get_product(product_id: int):
    result = get_product_by_id(product_id)
    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return result

@router.get("/search")
def get_search(max_price: float = Query(ge=0, le=1000)):
    return search_products_by_price(max_price)


@router.patch("/products/{product_id}")
def update_product(product_id: int, update: ProductUpdate):
    changes = update.model_dump(exclude_unset=True)

    if any (value is None for value in changes.values()):
        raise HTTPException(
            status_code=422,
            detail="Null values are not allowed"
        )
    result = update_product_in_db(product_id, update.name, update.price)
    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return result


@router.delete("/products/{product_id}")
def delete_product(product_id: int):
        result = delete_product_in_db(product_id)
        if not result:
            raise HTTPException(
                status_code=404,
                detail= "Product not found"
            )
        return {"message": "Product deleted successfully"}