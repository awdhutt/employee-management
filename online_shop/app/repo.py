from typing import List, Optional, Tuple
from .db import get_connection
from .models import Product

def list_products() -> List[Product]:
    sql = "SELECT product_id, name, price, stock FROM products ORDER BY product_id"
    out = []
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            for r in cur.fetchall():
                out.append(Product(product_id=r[0], name=r[1], price=float(r[2]), stock=int(r[3])))
    return out

def get_product(product_id: int) -> Optional[Product]:
    sql = "SELECT product_id, name, price, stock FROM products WHERE product_id=%s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (product_id,))
            r = cur.fetchone()
            if r:
                return Product(product_id=r[0], name=r[1], price=float(r[2]), stock=int(r[3]))
    return None

def create_product(name: str, price: float, stock: int) -> Product:
    sql = "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (name, price, stock))
            conn.commit()
            pid = cur.lastrowid
            return Product(product_id=pid, name=name, price=price, stock=stock)

def update_product(product_id: int, name: str, price: float, stock: int) -> Optional[Product]:
    sql = "UPDATE products SET name=%s, price=%s, stock=%s WHERE product_id=%s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (name, price, stock, product_id))
            conn.commit()
            if cur.rowcount == 0:
                return None
    return get_product(product_id)

def delete_product(product_id: int) -> bool:
    sql = "DELETE FROM products WHERE product_id=%s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (product_id,))
            conn.commit()
            return cur.rowcount > 0

def create_order(customer_name: str, items: List[Tuple[int,int]]) -> int:
    """
    items = list of (product_id, quantity)
    Validates stock, calculates total, creates order & items transactionally.
    """
    with get_connection() as conn:
        try:
            conn.start_transaction()
            total = 0.0
            price_map = {}

            # Validate & compute total
            for (pid, qty) in items:
                with conn.cursor() as cur:
                    cur.execute("SELECT price, stock FROM products WHERE product_id=%s", (pid,))
                    r = cur.fetchone()
                    if not r:
                        raise ValueError(f"Product {pid} not found")
                    price, stock = float(r[0]), int(r[1])
                    if qty <= 0 or qty > stock:
                        raise ValueError(f"Invalid qty for product {pid}. In stock: {stock}")
                    price_map[pid] = price
                    total += price * qty

            # Create order
            with conn.cursor() as cur:
                cur.execute("INSERT INTO orders (customer_name, total_amount) VALUES (%s, %s)", (customer_name, total))
                order_id = cur.lastrowid

            # Items + update stock
            for (pid, qty) in items:
                price = price_map[pid]
                with conn.cursor() as cur:
                    cur.execute("""INSERT INTO order_items (order_id, product_id, quantity, unit_price)
                                   VALUES (%s, %s, %s, %s)""", (order_id, pid, qty, price))
                    cur.execute("UPDATE products SET stock = stock - %s WHERE product_id=%s", (qty, pid))

            conn.commit()
            return order_id
        except Exception:
            conn.rollback()
            raise
