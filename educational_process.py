#!C:\Python310\python.exe

import cgi
import cgitb
import mysql.connector
import http.cookies
import os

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

enrollment_no = form.getvalue('enrollment_no')
registration_no = form.getvalue('registration_no')
semester = form.getvalue('semester')
tenth_percentage = form.getvalue('10th_percentage')
twelfth_percentage = form.getvalue('12th_percentage')
mentor_name = form.getvalue('mentor_name')
mother_occupation = form.getvalue('mother_occupation')
mother_mobile = form.getvalue('mother_mobile')
father_occupation = form.getvalue('father_occupation')
father_mobile = form.getvalue('father_mobile')
languages = form.getvalue('languages')
mother_tongue = form.getvalue('mother_tongue')

# -------------------------
# Database Connection
# -------------------------
from dbconnect import get_db_connection

try:
    mydb = get_db_connection()
    mycursor = mydb.cursor()

    query = """
    UPDATE student_profile SET
        enrollment_no=%s,
        registration_no=%s,
        semester=%s,
        tenth_percent=%s,
        twelfth_percent=%s,
        mentor_name=%s,
        mother_occupation=%s,
        mother_mobile=%s,
        father_occupation=%s,
        father_mobile=%s,
        languages=%s,
        mother_tongue=%s,
        updated_at=NOW()
    WHERE user_id=%s
    """

    values = (
        enrollment_no,
        registration_no,
        semester,
        tenth_percentage,
        twelfth_percentage,
        mentor_name,
        mother_occupation,
        mother_mobile,
        father_occupation,
        father_mobile,
        languages,
        mother_tongue,
        user_id
    )

    mycursor.execute(query, values)
    mydb.commit()

    print("""
    <script>
        alert("Educational Information Saved Successfully!");
        window.location.href = "personal_insights.py";
    </script>
    """)

except mysql.connector.Error as err:
    print(f"""
    <script>
        alert("Database Error: {err}");
        window.history.back();
    </script>
    """)