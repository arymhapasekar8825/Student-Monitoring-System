#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection

cgitb.enable()
print("Content-Type: text/html\n")

import stdheader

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
# Get student_id
# -------------------------
db = get_db_connection()
cursor = db.cursor(dictionary=True)

cursor.execute("SELECT student_id FROM student_profile WHERE user_id=%s", (user_id,))
student = cursor.fetchone()

if not student:
    print("<script>alert('Please complete profile first');window.location='personal_info.py'</script>")
    exit()

student_id = student['student_id']

# -------------------------
# Fetch Existing Data
# -------------------------
cursor.execute("SELECT * FROM sem3 WHERE student_id=%s", (student_id,))
marks = cursor.fetchone()

if not marks:
    marks = {}

print(f"""
<div class="main-content">
<div class="page-content">
<div class="container-fluid">

<div class="row">
    <div class="col-12">
        <div class="page-title-box">
            <h4 class="mb-0">Semester 3 Marks</h4>
        </div>
    </div>
</div>

<div class="row">
<div class="col-lg-12">
<div class="card">
<div class="card-body">

<form action="save_sem3.py" method="post">

""")

# Default subjects for Semester 2
default_subjects = {
    1: "DSU - 313301",
    2: "DMS - 313302",
    3: "DTE - 313303",
    4: "OOP - 313304",
}

for i in range(1, 6):

    # If record exists, use DB value
    subject_value = marks.get(f"subject{i}", "")

    # If no DB value and subject is in default list
    if not subject_value and i in default_subjects:
        subject_value = default_subjects[i]

    # Make first 3 subjects readonly
    readonly_attr = "readonly" if i in default_subjects else ""

    print(f"""
    <div class="row border rounded p-3 mb-4">
        <h5 class="mb-3">Subject {i}</h5>

        <div class="col-lg-4">
            <label class="form-label">Subject Name</label>
            <input class="form-control form-control-sm" type="text" 
            name="subject{i}" value="{subject_value}" {readonly_attr} >
        </div>

        <div class="col-lg-2">
            <label class="form-label">Test 1</label>
            <input class="form-control form-control-sm" type="number" 
            name="sub{i}t1" value="{marks.get(f'sub{i}t1','')}" >
        </div>

        <div class="col-lg-2">
            <label class="form-label">Test 2</label>
            <input class="form-control form-control-sm" type="number" 
            name="sub{i}t2" value="{marks.get(f'sub{i}t2','')}" >
        </div>

        <div class="col-lg-2">
            <label class="form-label">MSBTE Result</label>
            <input class="form-control form-control-sm" type="text" 
            name="sub{i}res" value="{marks.get(f'sub{i}res','')}" >
        </div>

        <div class="col-lg-2">
            <label class="form-label">Attendance %</label>
            <input class="form-control form-control-sm" type="number" step="0.01"
            name="sub{i}attendance" value="{marks.get(f'sub{i}attendance','')}">
        </div>
    </div>
    """)

print("""
<button type="submit" class="btn btn-primary">Save Semester 3 Marks</button>

</form>

</div>
</div>
</div>
</div>

</div>
</div>
</div>
""")

import footer