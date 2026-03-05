#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection

cgitb.enable()
print("Content-Type: text/html\n")

# -------------------------
# Admin Check
# -------------------------
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
role = cookie.get("role")

if not role or role.value != "faculty":
    print("<script>window.location='login.py'</script>")
    exit()

form = cgi.FieldStorage()
user_id = form.getvalue("user_id")

if not user_id:
    print("<script>window.location='students_list.py'</script>")
    exit()

db = get_db_connection()
cursor = db.cursor(dictionary=True)

cursor.execute("SELECT * FROM student_profile WHERE user_id=%s", (user_id,))
data = cursor.fetchone()

if not data:
    print("<script>alert('Student not found');window.location='admin_students_list.py';</script>")
    exit()

html_rows = ""
for key, value in data.items():
    html_rows += f"""
    <tr>
        <th>{key}</th>
        <td>{value if value else ''}</td>
    </tr>
    """

print(f"""
<!DOCTYPE html>
<html>
<head>
<title>Student Profile</title>

<style>
      .print-btn {{
    margin: 20px 0;
    text-align: right;
}}

.print-btn button,
.print-btn a {{
    display: inline-block;
    padding: 8px 18px;
    margin-left: 10px;
    font-size: 14px;
    font-weight: 600;
    border-radius: 4px;
    text-decoration: none;
    border: none;
    cursor: pointer;
    transition: 0.3s ease;
}}

/* Print Button */
.print-btn button {{
    background-color: #007bff;
    color: white;
}}

.print-btn button:hover {{
    background-color: #0056b3;
}}

/* Back Button */
.print-btn a {{
    background-color: #6c757d;
    color: white;
}}

.print-btn a:hover {{
    background-color: #545b62;
}}

body {{
    font-family: Arial, sans-serif;
}}

.container {{
    width: 850px;
    margin: auto;
}}

.header {{
    text-align: center;
    font-weight: bold;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
}}
      

td, th {{
    border: 1px solid black;
    padding: 6px;
    font-size: 14px;
}}

.section-title {{
    text-align: center;
    font-weight: bold;
    background-color: #f2f2f2;
}}

.print-btn {{
    margin: 15px 0;
}}

@media print {{
    .print-btn {{
        display: none;
    }}
}}
</style>

<script>
function printPage() {{
    window.print();
}}
</script>

</head>
<body>

<div class="container">


<br><br>
<!-- HEADER IMAGE -->
<div class="header-img">
    <img src="assets/images/header/HeaderImg.jpg" alt="Header Image" style="width: 100%; height: auto;">
</div>


<table>
<tr>
<th colspan="4" class="section-title">STUDENT PROFILE</th>
</tr>

<tr>
<td><b>Name of Student:</b></td>
<td colspan="3">{data['first_name']} {data['middle_name']} {data['last_name']}</td>
</tr>
<tr>
<td><b>Name of Mentor:</b></td>
<td colspan="3">{data['mentor_name']} </td>
</tr>

<tr>
<th colspan="4" class="section-title">PERSONAL INFORMATION</th>
</tr>

<tr>
<td><b>Semester:</b> {data.get('semester','')}</td>

<td><b>Enrollment No:</b> {data.get('enrollment_no','')}</td>


<td><b>Registarion No:</b> {data.get('registration_no','')}</td>

</tr>

<tr>
<td><b>Blood Group:</b> {data.get('blood_group','')}</td>

<td><b>Birth Date:</b> {data.get('date_of_birth','')}</td>

<td><b>Aadhar No:</b> {data.get('aadhar_no','')}</td>

</tr>

<tr>
<td><b>Mobile No:</b> {data.get('phone_number','')}</td>

<td><b>Emegency No:</b> {data.get('parent_number','')}</td>

<td><b>Email:</b> {data.get('email','')}</td>

</tr>


<tr>
<td colspan="2"><b>Father's Occupation: </b>{data.get('father_occupation','')}</td>
<td colspan="2"><b>Mobile No. :</b>{data.get('father_mobile','')}</td>
</tr>

<tr>
<td colspan="2"><b>Mother's Occupation: </b>{data.get('mother_occupation','')}</td>
<td colspan="2"><b>Mobile No. : </b>{data.get('mother_mobile','')}</td>
</tr>

<tr>
<td colspan="2"><b>Languages Known:  </b>{data.get('languages','')}</td>
<td colspan="2"><b>Mother Tongue: </b>{data.get('mother_tongue','')}</td>

</tr>

<tr>
<td colspan="4"><b>Local Address:</b><br>{data.get('local_address','')}</td>
</tr>

<tr>
<td colspan="4"><b>Permanent Address:</b><br>{data.get('permanent_address','')}</td>
</tr>

<tr>
<th colspan="4" class="section-title">Educational Details</th>
</tr>
<tr>
<td colspan="2"><b>10th %:  </b>{data.get('tenth_percent','')}</td>
<td colspan="2"><b>12th % (if passed): </b>{data.get('twelfth_percent','')}</td>

</tr>
<tr>
<th colspan="4" class="section-title">ADDITIONAL INFORMATION</th>
</tr>

<tr>
<td colspan="4"><b>Extracurricular Activities:</b><br>{data.get('extracurricular','')}</td>
</tr>

<tr>
<td colspan="4"><b>Sports / Intrest:</b><br>{data.get('sports','')}</td>
</tr>

<tr>
<td colspan="4"><b>Cultural Activities:</b><br>{data.get('cultural','')}</td>
</tr>
<tr>
<td colspan="4"><b>Hobbies:</b><br>{data.get('hobbies','')}</td>
</tr>

<tr>
<td colspan="4"><b>Skills:</b><br>{data.get('skills','')}</td>
</tr>

<tr>
<td colspan="4"><b>Goal of Life:</b><br>{data.get('goal','')}</td>
</tr>

<tr>
<td colspan="4"><b>Health Problem:</b><br>{data.get('health_problem','')}</td>
</tr>

<tr>
<td colspan="4"><b>Any Other Problem:</b><br>{data.get('other_problem','')}</td>
</tr>

<tr>
<td colspan="4"><b>Mentor Remark:</b><br>{data.get('mentor_remark','')}</td>
</tr>

</table>

<div class="print-btn">
    <button onclick="printPage()">Print</button>
    <a href="student_list.py">Back</a>
</div>
</div>
</body>
</html>
""")