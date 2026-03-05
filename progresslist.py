#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection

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

db = get_db_connection()
cursor = db.cursor(dictionary=True)

query = """
SELECT student_id, user_id, first_name, last_name, enrollment_no, semester,phone_number
FROM student_profile
"""
cursor.execute(query)
students = cursor.fetchall()

rows = ""
sr = 1
for s in students:
    rows += f"""
    <tr>
        <td>{sr}</td>
        <td>{s['first_name'] or ''} {s['last_name'] or ''}</td>
        <td>{s['enrollment_no'] or ''}</td>
        <td>{s['semester'] or ''}</td>
        <td>{s['phone_number'] or ''}</td>
        
        <td>
            <a href="view_progress.py?user_id={s['user_id']}">
                <button class="btn btn-info btn-sm">View</button>
            </a>
        </td>
    </tr>
    """
    sr += 1

import tpo_header
print(f'''
<div class="main-content">

                <div class="page-content">
                    <div class="container-fluid">

                        <!-- start page title -->
                        <div class="row">
                            <div class="col-12">
                                <div class="page-title-box d-flex align-items-center justify-content-between">
                                    <h4 class="mb-0">Student List</h4>

                                    <div class="page-title-right">
                                         
                                    </div>

                                </div>
                            </div>
                        </div>
                        <!-- end page title -->
                        
                        <div class="row">
                            <div class="col-12">
                                <div class="card">
                                    <div class="card-body">
        
                                        <h4 class="card-title">Student List</h4>
                                         
        
                                        <table id="datatable" class="table table-bordered dt-responsive nowrap" style="border-collapse: collapse; border-spacing: 0; width: 100%;">
                                            <thead>
                                            <tr>
                                                <th>Sr.No</th>
<th>Name</th>
<th>Enrollment</th>
<th>Semester</th>
<th>Phone Number</th>
<th>Action</th>
                                            </tr>
                                            </thead>
                                               
        
                                            <tbody>
    {rows}
</tbody>
                                        </table>
        
                                    </div>
                                </div>
                            </div> <!-- end col -->
                        </div> <!-- end row -->
         

                    </div> <!-- container-fluid -->
                </div>
                <!-- End Page-content -->
''')

import footer
