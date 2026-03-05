#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
import mysql.connector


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


cgitb.enable()
print("Content-Type: text/html\n")

import tpo_header

# Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port=3307,
    database="profile_db"
)

cursor = conn.cursor()

# Fetch Meetings with student count
cursor.execute("""
SELECT m.meeting_id, m.meeting_date, COUNT(s.id) as total_students
FROM meetings m
LEFT JOIN meeting_students s ON m.meeting_id = s.meeting_id
GROUP BY m.meeting_id
ORDER BY m.meeting_id DESC
""")

meetings = cursor.fetchall()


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
<th>ID</th>
<th>Date</th>
<th>Total Students</th>
<th>Action</th>
</tr>
                                            </thead>
      
                                               
        
                                            <tbody>
      
    ''')

if meetings:
    for m in meetings:
        print(f'''
        <tr>
            <td>{m[0]}</td>
            <td>{m[1]}</td>
            <td>{m[2]}</td>
            <td>
                <a href="view_single.py?id={m[0]}" class="btn btn-info btn-sm">View</a>
                <a href="delete_meeting.py?id={m[0]}" 
                   class="btn btn-danger btn-sm"
                   onclick="return confirm('Are you sure you want to delete this meeting?');">
                   Delete
                </a>
            </td>
        </tr>
        ''')
else:
    print('''
    <tr>
        <td colspan="4" class="text-center">No Meetings Found</td>
    </tr>
    ''')

print('''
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


cursor.close()
conn.close()

import footer