# app.py
import os
import json
import mariadb
from flask import Flask, jsonify

app = Flask(__name__)

# Load DB config from environment variables with defaults
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3307))
DB_USER = os.getenv("DB_USER", "myuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "mypass")
DB_NAME = os.getenv("DB_NAME", "testdb")


@app.route('/')
def hello():
    print("Hello endpoint was reached!")
    return "Hello from Flask in Docker!"

@app.route("/get_db_data")
def index():
    try:
        conn = mariadb.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        cur = conn.cursor()
        cur.execute("SELECT * from users")
        result = cur.fetchall()
        print(result)
        conn.close()
        return jsonify({"status": "ok", "data": result})
    except mariadb.Error as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    # Using flask run will not use this block, but if we run the app directly, we can set host and port here
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    app.run(host=host, port=port, debug=True)