#!C:\Python310\python.exe

import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection

cgitb.enable()
print("Content-Type: text/html\n")

# -------------------------
# Check Login
# -------------------------
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")

if not user:
    print("<script>window.location='login.py'</script>")
    exit()

user_id = user.value

# -------------------------
# Get Form Data
# -------------------------
form = cgi.FieldStorage()

first_name = form.getvalue('first_name')
middle_name = form.getvalue('middle_name')
last_name = form.getvalue('last_name')
gender = form.getvalue('gender')
dob = form.getvalue('dob')
aadhar_no = form.getvalue('aadhar_no')
email = form.getvalue('email')
contact_no = form.getvalue('contact_no')
parent_no = form.getvalue('parent_no')
local_address = form.getvalue('local_address')
permanent_address = form.getvalue('permanent_address')
pincode = form.getvalue('pincode')
category = form.getvalue('category')
blood_group = form.getvalue('blood_group')

try:
    db = get_db_connection()
    cursor = db.cursor()

    # 🔎 Check if record already exists
    cursor.execute("SELECT student_id FROM student_profile WHERE user_id=%s", (user_id,))
    exists = cursor.fetchone()

    if exists:
        # UPDATE
        query = """
        UPDATE student_profile SET
            first_name=%s,
            middle_name=%s,
            last_name=%s,
            gender=%s,
            date_of_birth=%s,
            aadhar_no=%s,
            email=%s,
            phone_number=%s,
            parent_number=%s,
            local_address=%s,
            permanent_address=%s,
            pincode=%s,
            category=%s,
            blood_group=%s,
            updated_at=NOW()
        WHERE user_id=%s
        """

        values = (
            first_name,
            middle_name,
            last_name,
            gender,
            dob,
            aadhar_no,
            email,
            contact_no,
            parent_no,
            local_address,
            permanent_address,
            pincode,
            category,
            blood_group,
            user_id
        )

    else:
        # INSERT first time
        query = """
        INSERT INTO student_profile (
            user_id,
            first_name,
            middle_name,
            last_name,
            gender,
            date_of_birth,
            aadhar_no,
            email,
            phone_number,
            parent_number,
            local_address,
            permanent_address,
            pincode,
            category,
            blood_group,
            created_at,
            updated_at
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
        """

        values = (
            user_id,
            first_name,
            middle_name,
            last_name,
            gender,
            dob,
            aadhar_no,
            email,
            contact_no,
            parent_no,
            local_address,
            permanent_address,
            pincode,
            category,
            blood_group
        )

    cursor.execute(query, values)
    db.commit()

    print("""
    <script>
        window.location.href = "educational_info.py";
    </script>
    """)

except Exception as e:
    print(f"<script>alert('Error: {e}');window.history.back();</script>")