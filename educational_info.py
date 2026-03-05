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
                        <h4 class="mb-0">Educational Information</h4>
                    </div>
                </div>
            </div>
            <!-- end page title -->

            <!-- Start Form Sizing -->
            <div class="row">
                <div class="col-lg-12">
                    <div class="card">
                        <div class="card-body">
                            <h4 class="card-title">Educational Information</h4>
                            <form action="educational_process.py" method="post" enctype="multipart/form-data">
                                <div class="row align-items-start">
                        
                                    
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Enrollment No.</label>
                                        <input class="form-control form-control-sm" type="text" name="enrollment_no" value="{student.get('enrollment_no','')}" required>
                                    </div>
      
                                    
                                    <div class="col-lg-6">
                                        <label class="form-label">Registration No.</label>
                                        <input class="form-control form-control-sm" type="text" name="registration_no" value="{student.get('registration_no','')}" required>
                                    </div>
      
                                     <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="semester">Semester</label>
                                                        <select class="form-control form-control-sm" id="semester" name="semester" required>
    <option value="">-- Select Semester --</option>

    <option value="1" {"selected" if student.get('semester')=='1' else ""}>First Semester</option>
    <option value="2" {"selected" if student.get('semester')=='2' else ""}>Second Semester</option>
    <option value="3" {"selected" if student.get('semester')=='3' else ""}>Third Semester</option>
    <option value="4" {"selected" if student.get('semester')=='4' else ""}>Fourth Semester</option>
    <option value="5" {"selected" if student.get('semester')=='5' else ""}>Fifth Semester</option>
    <option value="6" {"selected" if student.get('semester')=='6' else ""}>Sixth Semester</option>

</select>
                                                    </div>

                                      </div>
                                   
                                 
      
                                    <div class="col-lg-6">
                                        <label class="form-label">10th Percentage</label>
                                        <input class="form-control form-control-sm" type="number" name="10th_percentage" value="{student.get('tenth_percent','')}" min="0" max="100" step="0.01">
                                    </div>
                                    <div class="col-lg-6">
                                        <label class="form-label">12th Percentage (If Passed)</label>
                                        <input class="form-control form-control-sm" type="number" name="12th_percentage" value="{student.get('twelfth_percent','')}" min="0" max="100" step="0.01">
                                    </div>
      
                                                                        <div class="col-lg-6">
                                        <label class="form-label">Mentor Name</label>
                                        <input class="form-control form-control-sm" type="text" name="mentor_name" value="{student.get('mentor_name','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Mother's Occupation</label>
                                        <input class="form-control form-control-sm" type="text" name="mother_occupation" value="{student.get('mother_occupation','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Mother's Mobile</label>
                                        <input class="form-control form-control-sm" type="text" name="mother_mobile" value="{student.get('mother_mobile','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Father's Occupation</label>
                                        <input class="form-control form-control-sm" type="text" name="father_occupation" value="{student.get('father_occupation','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Father's Mobile</label>
                                        <input class="form-control form-control-sm" type="text" name="father_mobile" value="{student.get('father_mobile','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Language Known</label>
                                        <input class="form-control form-control-sm" type="text" name="languages" value="{student.get('languages','')}" required>
                                    </div>
      
                                    <div class="col-lg-6">
                                        <label class="form-label">Mother Tongue</label>
                                        <input class="form-control form-control-sm" type="text" name="mother_tongue" value="{student.get('mother_tongue','')}"   required>
                                    </div>
      

                                   
                                     </div>
                                <br>
                                <button type="submit" class="btn btn-primary">Save Profile</button>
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