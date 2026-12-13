
# Educational security demonstration only.
# Intentionally vulnerable. Do not deploy.

import sqlite3
from flask import Flask, request

app = Flask(__name__)


@app.route("/customer")
def find_customer():
    email = request.args.get("email", "")

    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    cursor.execute(
        "CREATE TABLE customers (email TEXT)"
    )

    # Use parameterized query to avoid SQL injection
    query = "SELECT * FROM customers WHERE email = ?"

    cursor.execute(query, (email,))
    results = cursor.fetchall()

    connection.close()

    return str(results)
