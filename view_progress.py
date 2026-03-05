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
    print("<script>window.location='student_list.py'</script>")
    exit()

db = get_db_connection()
cursor = db.cursor(dictionary=True)

# -------------------------
# Student Basic Info
# -------------------------
cursor.execute("SELECT * FROM student_profile WHERE user_id=%s", (user_id,))
student = cursor.fetchone()



# -------------------------
# Progress Tables
# -------------------------
progress = {}

for i in range(1,7):
    table = f"sem{i}progress"
    cursor.execute(f"SELECT * FROM {table} WHERE student_id=%s", (student.get('student_id',''),))
    progress[i] = cursor.fetchone()

# -------------------------
# Semester Result Tables
# -------------------------
sem_data = {}

for i in range(1,7):
    table = f"sem{i}"
    cursor.execute(f"SELECT * FROM {table} WHERE student_id=%s", (student.get('student_id',''),))
    sem_data[i] = cursor.fetchall()

print(f"""
<!DOCTYPE html>
<html>
<head>
<title>Student Progress Report</title>

<style>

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
font-family: Arial;
}}

.container {{
width: 900px;
margin: auto;
}}

table {{
width:100%;
border-collapse: collapse;
}}

td,th {{
border:1px solid black;
padding:5px;
font-size:13px;
}}

.section-title {{
text-align:center;
font-weight:bold;
background:#f2f2f2;
}}

.print-btn {{
margin:20px 0;
text-align:right;
}}

@media print {{
.print-btn {{
display:none;
}}
}}

</style>

<script>
function printPage(){{
window.print();
}}
</script>

</head>

<body>

<div class="container">

<br><br>

<div style="text-align:center;">
<img src="assets/images/header/HeaderImg.jpg" style="width:100%;">
</div>

<table>

      <tr>
<th colspan="8" class="section-title">Department of Computer Engineering </th>
</tr>
      <tr>
<th colspan="8" class="section-title">Student Mentoring System </th>
</tr>
      <tr>
<th colspan="8" >Student Progress Report</th>
</tr>
<tr>
<td colspan="8"><b>Name of Student:</b> {student['first_name']} {student['last_name']}</td>
</tr>

<tr>
<td colspan="4"><b>10th %:</b> {student.get('tenth_percent','')}</td>
<td colspan="4"><b>12th %:</b> {student.get('twelfth_percent','')}</td>
</tr>

<tr>
<th rowspan="2">Traits</th>
<th colspan="2">First Year</th>
<th colspan="2">Second Year</th>
<th colspan="2">Third Year</th>
<th rowspan="2">Overall</th>
</tr>

<tr>
<th>Sem I</th>
<th>Sem II</th>
<th>Sem III</th>
<th>Sem IV</th>
<th>Sem V</th>
<th>Sem VI</th>
</tr>

<tr>
<td><b>MSBTE Result</b></td>
<td>{progress[1]['msbte_result'] if progress[1] else ''}</td>
<td>{progress[2]['msbte_result'] if progress[2] else ''}</td>
<td>{progress[3]['msbte_result'] if progress[3] else ''}</td>
<td>{progress[4]['msbte_result'] if progress[4] else ''}</td>
<td>{progress[5]['msbte_result'] if progress[5] else ''}</td>
<td>{progress[6]['msbte_result'] if progress[6] else ''}</td>
<td></td>
</tr>

<tr>
<td><b>Confidence</b></td>
<td>{progress[1]['confidence'] if progress[1] else ''}</td>
<td>{progress[2]['confidence'] if progress[2] else ''}</td>
<td>{progress[3]['confidence'] if progress[3] else ''}</td>
<td>{progress[4]['confidence'] if progress[4] else ''}</td>
<td>{progress[5]['confidence'] if progress[5] else ''}</td>
<td>{progress[6]['confidence'] if progress[6] else ''}</td>
<td></td>
</tr>

<tr>
<td><b>Morale</b></td>
<td>{progress[1]['morale'] if progress[1] else ''}</td>
<td>{progress[2]['morale'] if progress[2] else ''}</td>
<td>{progress[3]['morale'] if progress[3] else ''}</td>
<td>{progress[4]['morale'] if progress[4] else ''}</td>
<td>{progress[5]['morale'] if progress[5] else ''}</td>
<td>{progress[6]['morale'] if progress[6] else ''}</td>
<td></td>
</tr>

<tr>
<td><b>Communication Skills</b></td>
<td>{progress[1]['communication_skills'] if progress[1] else ''}</td>
<td>{progress[2]['communication_skills'] if progress[2] else ''}</td>
<td>{progress[3]['communication_skills'] if progress[3] else ''}</td>
<td>{progress[4]['communication_skills'] if progress[4] else ''}</td>
<td>{progress[5]['communication_skills'] if progress[5] else ''}</td>
<td>{progress[6]['communication_skills'] if progress[6] else ''}</td>
<td></td>
</tr>

<tr>
<td><b>Other Skills</b></td>
<td>{progress[1]['other_skills'] if progress[1] else ''}</td>
<td>{progress[2]['other_skills'] if progress[2] else ''}</td>
<td>{progress[3]['other_skills'] if progress[3] else ''}</td>
<td>{progress[4]['other_skills'] if progress[4] else ''}</td>
<td>{progress[5]['other_skills'] if progress[5] else ''}</td>
<td>{progress[6]['other_skills'] if progress[6] else ''}</td>
<td></td>
</tr>

<tr>
<th colspan="8" class="section-title">Coursewise Results and Attendance</th>
</tr>
""")

# -------------------------
# Loop Semester Course Data
# -------------------------

for i in range(1,7):

    print(f"""
    <tr>
    <td colspan="8"><b>Semester {i}</b></td>
    </tr>

    <tr>
    <th>Course Code</th>
    <th>{(sem_data[i][0].get('subject1','') or '') if sem_data[i] else ''}</th>
    <th>{(sem_data[i][0].get('subject2','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('subject3','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('subject4','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('subject5','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('subject6','') or '') if sem_data[i] else ''}</th>
    <th></th>
    </tr>

    <tr>
    <th >Test 1</th>
    <th>{(sem_data[i][0].get('sub1t1','') or '') if sem_data[i] else ''}</th>
    <th>{(sem_data[i][0].get('sub2t1','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub3t1','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub4t1','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub5t1','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub6t1','') or '') if sem_data[i] else ''}</th>
    <th></th>
    </tr>

        <tr>
    <th>Test 2</th>
   
    <th>{(sem_data[i][0].get('sub1t2','') or '') if sem_data[i] else ''}</th>
    <th>{(sem_data[i][0].get('sub2t2','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub3t2','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub4t2','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub5t2','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub6t2','') or '') if sem_data[i] else ''}</th>
    <th></th>
    </tr>

    <tr>
    <th >MSBTE Result</th>
    <th>{(sem_data[i][0].get('sub1res','') or '') if sem_data[i] else ''}</th>
    <th>{(sem_data[i][0].get('sub2res','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub3res','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub4res','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub5res','') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub6res','') or '') if sem_data[i] else ''}</th>
    <th></th>
    </tr>

        <tr>
    <th >Attendance</th>
     <th>{(sem_data[i][0].get('sub1attendance') or '') if sem_data[i] else ''}</th>
    <th>{(sem_data[i][0].get('sub2attendance') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub3attendance') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub4attendance') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub5attendance') or '') if sem_data[i] else ''} </th>
    <th>{(sem_data[i][0].get('sub6attendance') or '') if sem_data[i] else ''}</th>
    <th></th>
    </tr>

    """)

   

print("""

<tr>
<td colspan="4"><b>Name & Sign of Mentor</b></td>
<td colspan="4"><b>Name & Sign of Class Teacher</b></td>
</tr>

<tr>
<td colspan="8" style="text-align:center;"><b>Sign of HOD</b></td>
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