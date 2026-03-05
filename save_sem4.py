#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection

cgitb.enable()
print("Content-Type: text/html\n")

cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")

if not user:
    print("<script>window.location='login.py'</script>")
    exit()

user_id = user.value
form = cgi.FieldStorage()

db = get_db_connection()
cursor = db.cursor()

# Get student_id
cursor.execute("SELECT student_id FROM student_profile WHERE user_id=%s", (user_id,))
student = cursor.fetchone()

if not student:
    print("<script>alert('Profile not found');window.location='personal_info.py'</script>")
    exit()

student_id = student[0]

# Check if record exists
cursor.execute("SELECT id FROM sem4 WHERE student_id=%s", (student_id,))
exists = cursor.fetchone()

values = []

for i in range(1, 6):
    values.extend([
        form.getvalue(f"subject{i}"),
        form.getvalue(f"sub{i}t1"),
        form.getvalue(f"sub{i}t2"),
        form.getvalue(f"sub{i}res"),
        form.getvalue(f"sub{i}attendance"),
    ])

values.append(student_id)

if exists:
    query = """
    UPDATE sem4 SET
    subject1=%s, sub1t1=%s, sub1t2=%s, sub1res=%s, sub1attendance=%s,
    subject2=%s, sub2t1=%s, sub2t2=%s, sub2res=%s, sub2attendance=%s,
    subject3=%s, sub3t1=%s, sub3t2=%s, sub3res=%s, sub3attendance=%s,
    subject4=%s, sub4t1=%s, sub4t2=%s, sub4res=%s, sub4attendance=%s,
    subject5=%s, sub5t1=%s, sub5t2=%s, sub5res=%s, sub5attendance=%s
    WHERE student_id=%s
    """
else:
    query = """
    INSERT INTO sem4 (
    subject1, sub1t1, sub1t2, sub1res, sub1attendance,
    subject2, sub2t1, sub2t2, sub2res, sub2attendance,
    subject3, sub3t1, sub3t2, sub3res, sub3attendance,
    subject4, sub4t1, sub4t2, sub4res, sub4attendance,
    subject5, sub5t1, sub5t2, sub5res, sub5attendance,
    student_id
    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

cursor.execute(query, tuple(values))
db.commit()

print("<script>alert('Semester 4 Marks Saved Successfully');window.location='sem4.py';</script>")