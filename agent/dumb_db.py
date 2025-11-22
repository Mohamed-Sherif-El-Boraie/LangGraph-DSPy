import sqlite3
import pandas as pd
import os

def dump_database_to_excel():
    db_path = "data/northwind.sqlite"
    if not os.path.exists(db_path):
        print("DB not found!")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cursor.fetchall()]
    
    print(f"Found tables: {tables}")
    

    output_path = os.path.join("data", "northwind_dump.xlsx")

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for table in tables:
            try:
                df = pd.read_sql_query(f'SELECT * FROM "{table}"', conn)


                sheet_name = table[:31]
                df.to_excel(writer, sheet_name=sheet_name, index=False)

            except Exception as e:
                print(f"Could not write table '{table}': {e}")
    
    conn.close()

if __name__ == "__main__":
    dump_database_to_excel()
