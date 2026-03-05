#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os
from dbconnect import get_db_connection
cgitb.enable()
print("Content-Type: text/html\n")

cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")

import stdheader



# -------------------------
# Check Login
# -------------------------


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
                            <form action="personal_info_process.py" method="post" enctype="multipart/form-data">
                                <div class="row align-items-start">

                                    
                                    <div class="col-lg-6">
                                        <label class="form-label">First Name</label>
                                        <input class="form-control form-control-sm" type="text" name="first_name" value="{student.get('first_name','')}" required>
                                    </div>
                                    <div class="col-lg-6">
                                        <label class="form-label">Middle Name</label>
                                        <input class="form-control form-control-sm" type="text" name="middle_name" value="{student.get('middle_name','')}" required>
                                    </div>
                                <div class="col-lg-6">
                                        <label class="form-label">Last Name</label>
                                        <input class="form-control form-control-sm" type="text" name="last_name" value="{student.get('last_name','')}" required>
                                    </div>
      
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Gender</label>
<select class="form-control form-control-sm" name="gender" required>
    <option value="">Select</option>
    <option value="Male" {"selected" if student.get('gender')=='Male' else ""}>Male</option>
    <option value="Female" {"selected" if student.get('gender')=='Female' else ""}>Female</option>
    <option value="Other" {"selected" if student.get('gender')=='Other' else ""}>Other</option>
</select>
                                    </div>
      
                                    
                                    <div class="col-lg-6">
                                        <label class="form-label">Date of Birth</label>
                                        <input class="form-control form-control-sm" type="date" name="dob" value="{student.get('date_of_birth','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Aadhar No</label>
                                        <input class="form-control form-control-sm" type="text" name="aadhar_no" value="{student.get('aadhar_no','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Email</label>
                                        <input class="form-control form-control-sm" type="email" name="email" value="{student.get('email','')}" required>
                                    </div>
                                    <div class="col-lg-6">
                                        <label class="form-label">Contact No</label>
                                        <input class="form-control form-control-sm" type="text" name="contact_no" value="{student.get('phone_number','')}" required>
                                    </div>
                                    <div class="col-lg-6">
                                        <label class="form-label">Parent Contact No</label>
                                        <input class="form-control form-control-sm" type="text" name="parent_no" value="{student.get('parent_number','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Local Address</label>
                                        <input class="form-control form-control-sm" type="text" name="local_address" value="{student.get('local_address','')}" required>
                                    </div>
      
                                    
                                      

                                    <div class="col-lg-6">
                                        <label class="form-label">Permanent Address</label>
                                        <input class="form-control form-control-sm" type="text" name="permanent_address" value="{student.get('permanent_address','')}" required >
                                    </div>
      
                         
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Pincode</label>
                                        <input class="form-control form-control-sm" type="text" name="pincode" value="{student.get('pincode','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Category</label>
                                        <input class="form-control form-control-sm" type="text" name="category" value="{student.get('category','')}" required>
                                    </div>

                                                                        <div class="col-lg-6">
                                        <label class="form-label">Blood Group</label>
                                        <input class="form-control form-control-sm" type="text" name="blood_group" value="{student.get('blood_group','')}" required>
                                    </div>

                                    
                                    
                                </div>
                                <br>
                                <button type="submit" class="btn btn-primary">Next</button>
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
