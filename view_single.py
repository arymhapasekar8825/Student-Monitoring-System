#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

# -------------------------
# Faculty Access Check
# -------------------------
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")
role = cookie.get("role")

if not user or not role or role.value != "faculty":
    print("<script>window.location='login.py'</script>")
    exit()

import tpo_header

form = cgi.FieldStorage()
meeting_id = form.getvalue("id")

if not meeting_id:
    print("<h3>Invalid Meeting ID</h3>")
    import footer
    exit()

# -------------------------
# Database Connection
# -------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port=3307,
    database="profile_db"
)

cursor = conn.cursor(dictionary=True)

# Fetch Meeting Details
cursor.execute("""
    SELECT meeting_date, points_discussed, suggestions
    FROM meetings
    WHERE meeting_id = %s
""", (meeting_id,))

meeting = cursor.fetchone()

if not meeting:
    print("<h3>Meeting Not Found</h3>")
    import footer
    exit()

# Fetch Students using JOIN
cursor.execute("""
    SELECT sp.first_name, sp.last_name, sp.enrollment_no
    FROM meeting_students ms
    JOIN student_profile sp 
        ON ms.student_id = sp.student_id
    WHERE ms.meeting_id = %s
""", (meeting_id,))

students = cursor.fetchall()

# -------------------------
# HTML OUTPUT
# -------------------------

print('''
<div class="main-content">
<div class="page-content">
<div class="container-fluid">

<div class="row">
<div class="col-12">
<div class="page-title-box">
<h4 class="mb-0">Meeting Details</h4>
</div>
</div>
</div>

<div class="row">
<div class="col-lg-12">
<div class="card">
<div class="card-body">
''')

print(f'''
<div class="mb-3">
<strong>Meeting Date:</strong> {meeting['meeting_date']}
</div>

<div class="mb-3">
<strong>Points Discussed:</strong>
<div class="border p-2 mt-1">{meeting['points_discussed']}</div>
</div>

<div class="mb-3">
<strong>Suggestions:</strong>
<div class="border p-2 mt-1">{meeting['suggestions']}</div>
</div>
''')

print('''
<h5 class="mt-4">Students Participated</h5>

<table class="table table-bordered table-striped mt-2">
<thead class="table-dark">
<tr>
<th>Sr.No</th>
<th>Student Name</th>
<th>Enrollment No</th>
</tr>
</thead>
<tbody>
''')

if students:
    count = 1
    for s in students:
        print(f'''
        <tr>
            <td>{count}</td>
            <td>{s['first_name']} {s['last_name']}</td>
            <td>{s['enrollment_no']}</td>
        </tr>
        ''')
        count += 1
else:
    print('''
    <tr>
        <td colspan="3" class="text-center">No Students Added</td>
    </tr>
    ''')

print('''
</tbody>
</table>

<a href="meeting_list.py" class="btn btn-secondary mt-3">Back to List</a>

</div>
</div>
</div>
</div>
</div>
</div>
''')

cursor.close()
conn.close()

import footer