from __future__ import annotations

import pandas as pd
from datetime import datetime, timedelta
import sqlite3
import os


def generate_synthetic_data(n_records: int = 100) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Generate synthetic sales, customer, and product data."""
    import random
    
    customers = []
    for i in range(1, n_records // 5 + 1):
        customers.append({"customer_id": i, "name": f"Customer_{i}", "city": random.choice(["NYC", "LA", "Chicago"])})
    
    products = []
    for i in range(1, 11):
        products.append({"product_id": i, "name": f"Product_{i}", "price": round(random.uniform(10, 500), 2)})
    
    sales = []
    base_date = datetime.now() - timedelta(days=90)
    for i in range(1, n_records + 1):
        sales.append({
            "sale_id": i,
            "customer_id": random.randint(1, n_records // 5),
            "product_id": random.randint(1, 10),
            "quantity": random.randint(1, 5),
            "date": (base_date + timedelta(days=random.randint(0, 90))).date(),
            "amount": round(random.uniform(10, 1000), 2),
        })
    
    return pd.DataFrame(customers), pd.DataFrame(products), pd.DataFrame(sales)


def load_to_sqlite(customers: pd.DataFrame, products: pd.DataFrame, sales: pd.DataFrame, db_path: str = "analytics.db") -> None:
    """Load dataframes into SQLite tables."""
    conn = sqlite3.connect(db_path)
    customers.to_sql("customers", conn, if_exists="replace", index=False)
    products.to_sql("products", conn, if_exists="replace", index=False)
    sales.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()


def compute_revenue_by_product(db_path: str = "analytics.db") -> pd.DataFrame:
    """Compute total revenue by product."""
    conn = sqlite3.connect(db_path)
    query = """
    SELECT p.name, SUM(s.amount) as total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.name
    ORDER BY total_revenue DESC
    """
    result = pd.read_sql_query(query, conn)
    conn.close()
    return result
