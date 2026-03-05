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
email = (form.getvalue("email") or "").strip()
password = (form.getvalue("password") or "").strip()
role = "faculty"

if not user_name or not email or not password:
    print("\n<script>alert('All fields required');window.history.back();</script>")
    sys.exit()

# 🔐 Hash password
hashed_password = hashlib.sha256(password.encode()).hexdigest()

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        port=3307,
        database="profile_db"
    )
    cursor = db.cursor()

    # Check user_name exists
    cursor.execute("SELECT id FROM users WHERE user_name=%s", (user_name,))
    if cursor.fetchone():
        print("\n<script>alert('user_name already exists');window.history.back();</script>")
        sys.exit()

    # Check email exists
    cursor.execute("SELECT id FROM users WHERE email=%s", (email,))
    if cursor.fetchone():
        print("\n<script>alert('Email already registered');window.history.back();</script>")
        sys.exit()

    # Insert into users table
    insert_query = """
    INSERT INTO users (user_name, email, password, role)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(insert_query, (user_name, email, hashed_password, role))
    db.commit()

    # Get auto-generated user id
    user_id = cursor.lastrowid

    # OPTIONAL: Create empty profile row immediately
    cursor.execute("INSERT INTO student_profile (user_id) VALUES (%s)", (user_id,))
    db.commit()

    # 🍪 Set Cookies
    cookie = http.cookies.SimpleCookie()
    cookie["user_id"] = str(user_id)
    cookie["role"] = role
    cookie["user_id"]["path"] = "/"
    cookie["role"]["path"] = "/"
    cookie["user_id"]["max-age"] = 3600
    cookie["role"]["max-age"] = 3600

    print(cookie.output())
    print()

    # Redirect to personal info page
    print("""
    <script>
        alert("Registration Successful!");
        window.location = "faculty_dashboard.py";
    </script>
    """)

except Exception as e:
    print("\n<script>alert('Database Error');</script>")
    print(str(e))