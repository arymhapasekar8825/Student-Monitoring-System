#!C:\Python310\python.exe

import cgi
import cgitb
import mysql.connector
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

goal = form.getvalue("goal")
extracurricular = form.getvalue("extracurricular")
sports = form.getvalue("sports")
cultural = form.getvalue("cultural")
hobbies = form.getvalue("hobbies")
skills = form.getvalue("skills")
health_problem = form.getvalue("health_problem")
other_problem = form.getvalue("other_problem")

# -------------------------
# Database Update
# -------------------------
try:
    mydb = get_db_connection()
    mycursor = mydb.cursor()

    query = """
    UPDATE student_profile SET
        goal=%s,
        extracurricular=%s,
        sports=%s,
        cultural=%s,
        hobbies=%s,
        skills=%s,
        health_problem=%s,
        other_problem=%s,
        updated_at=NOW()
    WHERE user_id=%s
    """

    values = (
        goal,
        extracurricular,
        sports,
        cultural,
        hobbies,
        skills,
        health_problem,
        other_problem,
        user_id
    )

    mycursor.execute(query, values)
    mydb.commit()

    print("""
    <script>
        alert("Personal Insights Saved Successfully!");
        window.location.href = "std_dashboard.py";
    </script>
    """)

except mysql.connector.Error as err:
    print(f"""
    <script>
        alert("Database Error: {err}");
        window.history.back();
    </script>
    """)