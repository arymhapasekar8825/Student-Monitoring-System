#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection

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
<h4 class="mb-0">Semester 6 Progress Evaluation</h4>
</div>
</div>
</div>

<div class="row">
<div class="col-lg-12">
<div class="card">
<div class="card-body">

<form action="save_sem1progress.py" method="post">

<label class="form-label">Select Student</label>
<select name="student_id" class="form-control mb-3" required>
<option value="">-- Select Student --</option>
''' + options.replace("\n", "") + '''

</select>

<label class="form-label">MSBTE Result</label>
<input type="text" name="msbte_result" class="form-control mb-3" required>

<label class="form-label">Confidence</label>
<select name="confidence" class="form-control mb-3" required>
<option value="">-- Select --</option>
<option value="Low">Low</option>
<option value="Medium">Medium</option>
<option value="High">High</option>
</select>

<label class="form-label">Morale</label>
<select name="morale" class="form-control mb-3" required>
<option value="">-- Select --</option>
<option value="Low">Low</option>
<option value="Medium">Medium</option>
<option value="High">High</option>
</select>

<label class="form-label">Communication Skills</label>
<select name="communication_skills" class="form-control mb-3" required>
<option value="">-- Select --</option>
<option value="Poor">Poor</option>
<option value="Average">Average</option>
<option value="Good">Good</option>
<option value="Excellent">Excellent</option>
</select>

<label class="form-label">Other Skills</label>
<textarea name="other_skills" class="form-control mb-3" rows="3"></textarea>

<button type="submit" class="btn btn-primary">
Save Semester 6 Progress
</button>

</form>

</div>
</div>
</div>
</div>

</div>
</div>
</div>
''')

import footer