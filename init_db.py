import os
import psycopg2
from urllib.parse import urlparse

# Connection details provided by user
DB_URL = "postgresql://postgres:kiosko147@db.tkhhcooomzarvyrtzosf.supabase.co:5432/postgres"

SQL_FILE = "supabase_schema.sql"

def init_db():
    try:
        print("Connecting to database...")
        conn = psycopg2.connect(DB_URL)
        cur = conn.cursor()
        
        print("Reading SQL schema...")
        with open(SQL_FILE, "r") as f:
            schema_sql = f.read()
            
        print("Executing schema...")
        cur.execute(schema_sql)
        conn.commit()
        
        print("Database initialized successfully!")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error initializing database: {e}")

if __name__ == "__main__":
    init_db()
