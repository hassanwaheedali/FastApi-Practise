from database import get_db_connection
from fastapi import FastAPI, HTTPException
from models import Product, ProductCreate, ProductResponse
from psycopg2.extras import RealDictCursor

app = FastAPI()


@app.get("/")
def greet():
    return "RUNNING FASTAPI WITH PYTHON"


@app.get("/products", response_model=ProductResponse)
def fetch_products():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "SELECT * FROM products"
        cursor.execute(query)
        products = cursor.fetchall()
        products = [
            Product(**product) for product in products
        ]  # Convert each product tuple to a Product model instance
        if products:
            return {"Products": products, "success": True}
        raise HTTPException(status_code=404, detail="No Products Found")
    except Exception as e:
        conn.rollback()  # rollback any pending transaction in case of error
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch products from database: {str(e)}"
        )
    finally:
        cursor.close()
        conn.close()


@app.get("/product/{id}")
def fetch_product_by_id(id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "SELECT * FROM products WHERE id = %s"
        cursor.execute(query, (id,))
        product = cursor.fetchone()
        product = (
            Product(**product) if product else None
        )  # Convert the product tuple to a Product model instance
        if product:
            return {"Product": product, "success": True}
        raise HTTPException(status_code=404, detail="Product Not Found")
    except Exception as e:
        conn.rollback()  # rollback any pending transaction in case of error
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch product from database: {str(e)}"
        )
    finally:
        cursor.close()
        conn.close()


@app.post("/product")
def add_product(product: ProductCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "INSERT INTO products (name, price, description, quantity) VALUES (%s, %s, %s, %s) RETURNING *"
        cursor.execute(
            query,
            (
                product.name,
                product.price,
                product.description,
                product.quantity,
            ),
        )
        result = cursor.fetchone()  # fetch the inserted product
        conn.commit()
        if result:
            return {
                "Product": result,
                "success": True,
                "message": "Product Added Successfully",
            }
    except Exception as e:
        conn.rollback()  # rollback any pending transaction in case of error
        raise HTTPException(
            status_code=500, detail=f"Failed to add product to database: {str(e)}"
        )
        # return {"message": "Failed to add product to database", "error": str(e)}
    finally:
        cursor.close()
        conn.close()


@app.put("/product")
def update_product(product: Product):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "UPDATE products SET name = %s, price = %s, description = %s, quantity = %s WHERE id = %s"
        cursor.execute(
            query,
            (
                product.name,
                product.price,
                product.description,
                product.quantity,
                product.id,
            ),
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Product Not Found")
        conn.commit()
        return {"message": "Product Updated Successfully", "success": True}
    except Exception as e:
        conn.rollback()
        raise HTTPException(
            status_code=500, detail=f"Failed to update product in database: {str(e)}"
        )
    finally:
        cursor.close()
        conn.close()


@app.delete("/product")
def delete_product(id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "DELETE FROM products WHERE id = %s"
        cursor.execute(query, (id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Product Not Found")
        conn.commit()
        return {"message": "Product Deleted Successfully", "success": True}
    except Exception as e:
        conn.rollback()
        return {"message": "Failed to delete product from database", "error": str(e)}
    finally:
        cursor.close()
        conn.close()


@app.get("/products/search/")
def search_product(q: str | None = None):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "SELECT DISTINCT ON (p.id) p.name, p.price, p.quantity, COALESCE(pp.url, 'default.jpg') as url FROM products p LEFT JOIN product_photos pp ON p.id = pp.product_id"
        if q:
            query += " WHERE p.name ILIKE %s ORDER BY p.id;"
            cursor.execute(query, (f"{q}%",))
        else:
            query += " ORDER BY p.id;"
            cursor.execute(query)
        if cursor.rowcount == 0:
            return {"message": "No Product Found"}
        result = cursor.fetchall()
        return {"products": result, "success": True}
    except Exception as e:
        conn.rollback()
        return {"message": "Failed To Search Products From Database", "error": str(e)}
    finally:
        cursor.close()
        conn.close()


# @app.get("/get")
# def get_details(id: int):
#     conn = get_db_connection()
#     cursor = conn.cursor(cursor_factory=RealDictCursor)
#     try:
#         query = "SELECT p.id, p.name as product_title, p.price, p.quantity, COALESCE(pp.url, 'default.jpg') as url FROM products p LEFT JOIN product_photos pp ON p.id = pp.product_id WHERE p.id = %s ORDER BY p.id;"
#         cursor.execute(query, (id,))
#         result = cursor.fetchone()
#         if result is None:
#             return {"message": f"No Product Found {id}"}
#         return {
#             "Product_Title": result["product_title"],
#             "Product_price": result["price"],
#             "quantity": result["quantity"],
#             "Success": True,
#         }
#     except Exception as e:
#         conn.rollback()
#         return {"message": "Failed To Get Products From Database", "error": str(e)}
#     finally:
#         cursor.close()
#         conn.close()


@app.get("/get")
def get_details(id: int):
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        query = "SELECT p.id, p.name as product_title, p.price, p.quantity, COALESCE(pp.url, 'default.jpg') as url FROM products p LEFT JOIN product_photos pp ON p.id = pp.product_id WHERE p.id = %s ORDER BY p.id;"
        cursor.execute(query, (id,))
        result = cursor.fetchall()
        if not result:
            raise HTTPException(status_code=404, detail=f"No Product Found {id}")
        url = []
        for product_images in result:
            url.append(product_images["url"])
        return {
            "Product_name": result[0]["product_title"],
            "Product_image": url,
            "Success": True,
        }
    except Exception as e:
        conn.rollback()
        return {"message": "Failed To Get Products From Database", "error": str(e)}
    finally:
        cursor.close()
        conn.close()
