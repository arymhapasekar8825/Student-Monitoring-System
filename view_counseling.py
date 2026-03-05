#!C:/Python310/python.exe

import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

import tpo_header

form = cgi.FieldStorage()
counseling_id = form.getvalue("id")

if not counseling_id:
    print("<h3>Invalid ID</h3>")
    import footer
    exit()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port=3307,
    database="profile_db"
)

cursor = conn.cursor()

# ✅ Updated JOIN Query
cursor.execute("""
SELECT 
    sp.first_name,
    sp.last_name,
    sp.enrollment_no,
    c.counseling_date,
    c.academic_problem,
    c.personal_problem,
    c.suggestion
FROM counseling c
JOIN student_profile sp
    ON c.student_id = sp.student_id
WHERE c.counseling_id = %s
""", (counseling_id,))

record = cursor.fetchone()

if not record:
    print("<h3>Record Not Found</h3>")
    import footer
    exit()

print('''
<div class="main-content">
<div class="page-content">
<div class="container-fluid">

<div class="row">
<div class="col-lg-12">
<div class="card">
<div class="card-body">
<h4 class="mb-4">Counseling Details</h4>
''')

print(f'''
<p><strong>Student Name:</strong> {record[0]} {record[1]}</p>
<p><strong>Enrollment No:</strong> {record[2]}</p>
<p><strong>Counseling Date:</strong> {record[3]}</p>

<hr>

<h5>Academic Problem</h5>
<div class="border p-3 mb-3">{record[4] or 'N/A'}</div>

<h5>Personal Problem</h5>
<div class="border p-3 mb-3">{record[5] or 'N/A'}</div>

<h5>Suggestion / Guidance Offered</h5>
<div class="border p-3 mb-3">{record[6] or 'N/A'}</div>

<a href="counseling_list.py" class="btn btn-secondary">Back to List</a>
''')

print('''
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