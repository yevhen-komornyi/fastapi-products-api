from database import get_connection


def get_all_products():
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, name, price FROM products;")
        rows = cur.fetchall()
        products = []
        for row in rows:
            products.append({
                "id": row[0],
                "name": row[1],
                "price": float(row[2])
            })
        return products


def get_product_by_id(product_id: int):
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT id, name, price FROM products WHERE id = %s",
            (product_id,)
        )
        product = cur.fetchone()
        if product is None:
            return None
        result = {
            "id": product[0],
            "name": product[1],
            "price": product[2]
        }
        return result


def create_product_in_db(name: str, price: float):
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO products (name, price) VALUES (%s, %s) RETURNING id, name, price;",
            (name, price)
        )
        result = cur.fetchone()

        created_product = {
            "id": result[0],
            "name": result[1],
            "price": result[2]
        }
        
        return created_product


def delete_product_in_db(product_id: int):
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "DELETE FROM products WHERE id = %s RETURNING id;",
            (product_id,)
        )
        id_deleted = cur.fetchone()
        return id_deleted is not None


def update_product_in_db(product_id: int, name: str | None, price: float | None):
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            UPDATE products
            SET
                name = COALESCE(%s, name),
                price = COALESCE(%s, price)
            WHERE id = %s
            RETURNING id, name, price
            """,
            (name, price, product_id)
        )
        result = cur.fetchone()
        if result is None:
            return None
        return {
            "id": result[0],
            "name": result[1],
            "price": result[2]
        }


def search_products_by_price(max_price: float):
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT id, name, price FROM products WHERE price <= %s",
            (max_price,)
        )
        rows = cur.fetchall()
        products = []
        for product in rows:
            products.append({
                "id": product[0],
                "name": product[1],
                "price": float(product[2])
            })

        return products