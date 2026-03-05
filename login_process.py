#!C:\Python310\python.exe

import cgi
import cgitb
import mysql.connector
import hashlib
import http.cookies
import sys

cgitb.enable()
print("Content-Type: text/html")

form = cgi.FieldStorage()
user_name = (form.getvalue("user_name") or "").strip()
password = (form.getvalue("password") or "").strip()

if not user_name or not password:
    print("\n<script>alert('All fields required');window.history.back();</script>")
    sys.exit()

# 🔐 Hash password (must match registration hashing)
hashed_password = hashlib.sha256(password.encode()).hexdigest()

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        port=3307,
        database="profile_db"
    )

    cursor = db.cursor(dictionary=True)

    query = """
    SELECT id, role 
    FROM users 
    WHERE user_name=%s AND password=%s
    """

    cursor.execute(query, (user_name, hashed_password))
    user = cursor.fetchone()

    if user:

        user_id = user["id"]
        role = user["role"]

        # 🍪 Create cookies
        cookie = http.cookies.SimpleCookie()
        cookie["user_id"] = str(user_id)
        cookie["role"] = role
        cookie["user_id"]["path"] = "/"
        cookie["role"]["path"] = "/"
        cookie["user_id"]["max-age"] = 3600
        cookie["role"]["max-age"] = 3600

        print(cookie.output())
        print()

        # Role-based redirect
        if role == "student":
            redirect_page = "std_dashboard.py"
        elif role == "faculty":
            redirect_page = "faculty_dashboard.py"
        else:
            redirect_page = "login.py"

        print(f"""
        <script>
            alert("Login Successful!");
            window.location = "{redirect_page}";
        </script>
        """)

    else:
        print("""
        <script>
            alert("Invalid user_name or Password!");
            window.location = "login.py";
        </script>
        """)

except Exception as e:
    print("<script>alert('Database Error');</script>")
    print(str(e))