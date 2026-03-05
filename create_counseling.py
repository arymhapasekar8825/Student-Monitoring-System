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
<div class="page-title-box">
<h4 class="mb-0">Student Counseling Form</h4>
</div>
</div>
</div>

<div class="row">
<div class="col-lg-12">
<div class="card">
<div class="card-body">

<form action="save_counseling.py" method="post">

<label class="form-label">Name of Student</label>
<select name="student" class="form-control">
            <option value="">-- Select Student  --</option>
            ''' + options.replace("\n", "") + '''
        </select>

<label class="form-label">Counseling Date</label>
<input type="date" name="counseling_date" class="form-control mb-3" required>

<h5>Problems Faced by the Student</h5>

<label class="form-label">Academic</label>
<textarea name="academic_problem" class="form-control mb-3" rows="3"></textarea>

<label class="form-label">Personal</label>
<textarea name="personal_problem" class="form-control mb-3" rows="3"></textarea>

<label class="form-label">Suggestion / Guidance Offered</label>
<textarea name="suggestion" class="form-control mb-3" rows="4"></textarea>

<button type="submit" class="btn btn-primary">Save Counseling Record</button>

</form>

</div>
</div>
</div>
</div>
</div>
</div>
''')

import footer