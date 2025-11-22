import sqlite3
from typing import List, Dict, Any

class SQLiteTool:
    def __init__(self, db_path: str = "data/northwind.sqlite"):
        self.db_path = db_path

    def get_schema(self) -> str:
        """Returns a schema for relevant tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        tables = ["vw_orders", "vw_order_items", "vw_products", "vw_customers", "vw_categories", "vw_suppliers", "vw_employees"]
        schema_str = []
        
        for table in tables:
            try:
                cursor.execute(f"PRAGMA table_info({table})")
                columns = [f"{row[1]} ({row[2]})" for row in cursor.fetchall()]
                schema_str.append(f"Table: {table}\nColumns: {', '.join(columns)}")
            except:
                pass
                
        conn.close()
        return "\n\n".join(schema_str)

    def execute_query(self, query: str) -> (List[Dict[str, Any]], str):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            cursor = conn.cursor()
            cursor.execute(query)
            rows = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return rows, None
        except Exception as e:
            conn.close()
            return None, str(e)