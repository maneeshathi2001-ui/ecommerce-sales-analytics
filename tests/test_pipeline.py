from __future__ import annotations

from pathlib import Path
from ecommerce_sales_analytics.pipeline import generate_synthetic_data, load_to_sqlite, compute_revenue_by_product


def test_pipeline(tmp_path: Path) -> None:
    db_path = tmp_path / "test.db"
    customers, products, sales = generate_synthetic_data(100)
    
    assert len(customers) > 0
    assert len(products) == 10
    assert len(sales) == 100
    
    load_to_sqlite(customers, products, sales, str(db_path))
    
    revenue = compute_revenue_by_product(str(db_path))
    assert len(revenue) > 0
    assert "total_revenue" in revenue.columns
