#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection   # ✅ IMPORT FIRST

cgitb.enable()
print("Content-Type: text/html\n")

# -------------------------
# Admin Access Check
# -------------------------
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")
role = cookie.get("role")

if not user or not role or role.value != "faculty":
    print("<script>window.location='login.py'</script>")
    exit()

# -------------------------
# Database Connection
# -------------------------
db = get_db_connection()
cursor = db.cursor(dictionary=True)

cursor.execute("""
    SELECT student_id, first_name, last_name, enrollment_no
    FROM student_profile
    ORDER BY first_name
""")

students = cursor.fetchall()

options = ""
for s in students:
    options += f"""
    <option value="{s['student_id']}">
        {s['first_name']} {s['last_name']} ({s['enrollment_no']})
    </option>
    """

import tpo_header
print('''
<div class="main-content">
<div class="page-content">
<div class="container-fluid">

<div class="row">
<div class="col-12">
<div class="page-title-box d-flex align-items-center justify-content-between">
<h4 class="mb-0">Create Student Meeting Report</h4>
</div>
</div>
</div>

<div class="row">
<div class="col-lg-12">
<div class="card">
<div class="card-body">

<form action="save_meeting.py" method="post">

<label class="form-label">Meeting Date</label>
<input type="date" name="meeting_date" class="form-control mb-3" required>

<h4>Students</h4>

<div id="studentContainer">
''')

# First 5 dropdowns
for i in range(1, 6):
    print(f'''
    <div class="mb-2">
        <select name="student{i}" class="form-control">
            <option value="">-- Select Student {i} --</option>
            {options}
        </select>
    </div>
    ''')

print('''
</div>

<button type="button" onclick="addStudentField()" class="btn btn-primary mb-3">
+ Add Student
</button>

<h4>Meeting Details</h4>

<label class="form-label">Points Discussed</label>
<textarea name="points_discussed" class="form-control mb-3" required></textarea>

<label class="form-label">Suggestions</label>
<textarea name="suggestions" class="form-control mb-3" required></textarea>

<button type="submit" class="btn btn-primary">Save Meeting</button>

</form>

</div>
</div>
</div>
</div>
</div>
</div>

<script>
let studentCount = 5;
const maxStudents = 15;

function addStudentField() {
    if (studentCount >= maxStudents) {
        alert("Maximum 15 students allowed");
        return;
    }

    studentCount++;

    const container = document.getElementById("studentContainer");

    const div = document.createElement("div");
    div.className = "mb-2";

    div.innerHTML = `
        <select name="student${studentCount}" class="form-control">
            <option value="">-- Select Student ${studentCount} --</option>
            ''' + options.replace("\n", "") + '''
        </select>
    `;

    container.appendChild(div);
}
</script>
''')

import footer