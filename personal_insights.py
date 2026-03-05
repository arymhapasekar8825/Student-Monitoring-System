#!C:\Python310\python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n")

import http.cookies
import os
from dbconnect import get_db_connection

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
# Fetch Existing Data
# -------------------------
db = get_db_connection()
cursor = db.cursor(dictionary=True)

cursor.execute("SELECT * FROM student_profile WHERE user_id=%s", (user_id,))
student = cursor.fetchone()

if not student:
    student = {}


import stdheader

print(f'''
<div class="main-content">
    <div class="page-content">
        <div class="container-fluid">

            <!-- start page title -->
            <div class="row">
                <div class="col-12">
                    <div class="page-title-box d-flex align-items-center justify-content-between">
                        <h4 class="mb-0">Personal Information</h4>
                    </div>
                </div>
            </div>
            <!-- end page title -->

            <!-- Start Form Sizing -->
            <div class="row">
                <div class="col-lg-12">
                    <div class="card">
                        <div class="card-body">
                            <h4 class="card-title">Personal Information</h4>
                            <form action="personal_insights_process.py" method="post" enctype="multipart/form-data">
                                <div class="row align-items-start">

                                    
                                    <div class="col-lg-6">
                                        <label class="form-label">Goal</label>
                                        <input class="form-control form-control-sm" type="text" name="goal" value="{student.get('goal','')}" required>
                                    </div>
                                    <div class="col-lg-6">
                                        <label class="form-label">Extra Curricular Activities</label>
                                        <input class="form-control form-control-sm" type="text" name="extracurricular" value="{student.get('extracurricular','')}" required>
                                    </div>
                                <div class="col-lg-6">
                                        <label class="form-label">Sports</label>
                                        <input class="form-control form-control-sm" type="text" name="sports" value="{student.get('sports','')}" required>
                                    </div>
      
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Cultural Activities</label>
                                        <input class="form-control form-control-sm" type="text" name="cultural" value="{student.get('cultural','')}" required>
                                    </div>
      
      
                                    
                                    <div class="col-lg-6">
                                        <label class="form-label">Hobbies</label>
                                        <input class="form-control form-control-sm" type="text" name="hobbies" value="{student.get('hobbies','')}" required>
                                    </div>
                                <div class="col-lg-6">
                                        <label class="form-label">Skills</label>
                                        <input class="form-control form-control-sm" type="text" name="skills" value="{student.get('skills','')}" required>
                                    </div>
      
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Health Problem</label>
                                        <input class="form-control form-control-sm" type="text" name="health_problem" value="{student.get('health_problem','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Other Problem</label>
                                        <input class="form-control form-control-sm" type="text" name="other_problem" value="{student.get('other_problem','')}"   required>
                                    </div>
      
                                    
                                    
                                </div>
                                <br>
                                <button type="submit" class="btn btn-primary">Save</button>
                            </form>
                            
                        </div>
                    </div>
                </div>
            </div>
            <!-- End Form Sizing -->

        </div> <!-- container-fluid -->
    </div>
    <!-- End Page-content -->
</div>
''')

import footer
