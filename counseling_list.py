#!C:/Python310/python.exe

import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

import tpo_header

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port=3307,
    database="profile_db"
)

cursor = conn.cursor()

# ✅ Proper JOIN Query
cursor.execute("""
SELECT 
    c.counseling_id,
    c.counseling_date,
    sp.first_name,
    sp.last_name,
    sp.enrollment_no
FROM counseling c
JOIN student_profile sp
    ON c.student_id = sp.student_id
ORDER BY c.counseling_id DESC
""")

records = cursor.fetchall()

print('''
<div class="main-content">
<div class="page-content">
<div class="container-fluid">

<div class="row">
<div class="col-12">
<div class="page-title-box">
<h4 class="mb-0">Counseling Records</h4>
</div>
</div>
</div>

<div class="row">
<div class="col-12">
<div class="card">
<div class="card-body">

<table id="datatable" class="table table-bordered dt-responsive nowrap" style="width:100%;">
<thead>
<tr>
<th>Sr.No</th>
<th>Student Name</th>
<th>Enrollment</th>
<th>Counseling Date</th>
<th>Action</th>
</tr>
</thead>
<tbody>
''')

if records:
    sr_no = 1
    for r in records:
        print(f'''
        <tr>
            <td>{sr_no}</td>
            <td>{r[2]} {r[3]}</td>
            <td>{r[4]}</td>
            <td>{r[1]}</td>
            <td>
                <a href="view_counseling.py?id={r[0]}" class="btn btn-info btn-sm">View</a>
                <a href="delete_counseling.py?id={r[0]}" 
                   class="btn btn-danger btn-sm"
                   onclick="return confirm('Are you sure you want to delete this counseling record?');">
                   Delete
                </a>
            </td>
        </tr>
        ''')
        sr_no += 1
else:
    print('''
    <tr>
        <td colspan="5" class="text-center">No Counseling Records Found</td>
    </tr>
    ''')

print('''
</tbody>
</table>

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