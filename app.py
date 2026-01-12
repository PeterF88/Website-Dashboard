import os
import psycopg2
from flask import Flask, jsonify, render_template
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

DATABASE_URL = os.getenv('DATABASE_URL')

def get_db_connection():
    return psycopg2.connect(DATABASE_URL)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/metrics')
def get_metrics():
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # 1. Active users (users who have added more than one tournament)
        cur.execute("""
            SELECT COUNT(*) 
            FROM (
                SELECT user_id 
                FROM tournament_entries 
                GROUP BY user_id 
                HAVING COUNT(*) > 1
            ) AS active_users
        """)
        active_users_count = cur.fetchone()[0]

        # 2. Number of tournament entries
        cur.execute("SELECT COUNT(*) FROM tournament_entries")
        total_entries = cur.fetchone()[0]

        # 3. Distribution of tournament entries by user (Display user by email)
        cur.execute("""
            SELECT u.email, COUNT(te.id) as entry_count
            FROM users u
            JOIN tournament_entries te ON u.id = te.user_id
            GROUP BY u.email
            ORDER BY entry_count DESC
        """)
        distribution = [{"email": row[0], "count": row[1]} for row in cur.fetchall()]

        return jsonify({
            "active_users": active_users_count,
            "total_entries": total_entries,
            "distribution": distribution
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
