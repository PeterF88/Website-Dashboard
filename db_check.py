import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def check_schema():
    conn = None
    try:
        conn = psycopg2.connect(os.getenv('DATABASE_URL'))
        cur = conn.cursor()
        print("Connected to database")

        # List all tables
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        """)
        tables = cur.fetchall()
        print(f"Tables: {[t[0] for t in tables]}")

        for table in tables:
            table_name = table[0]
            print(f"\nColumns in {table_name}:")
            cur.execute("""
                SELECT column_name, data_type 
                FROM information_schema.columns 
                WHERE table_name = %s
            """, (table_name,))
            columns = cur.fetchall()
            for col in columns:
                print(f"  {col[0]}: {col[1]}")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    check_schema()
