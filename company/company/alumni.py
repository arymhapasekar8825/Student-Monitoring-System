#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n") 
import header

print('''
<div class="main-content">

                <div class="page-content">
                    <div class="container-fluid">

                        <!-- start page title -->
                        <div class="row">
                            <div class="col-12">
                                <div class="page-title-box d-flex align-items-center justify-content-between">
                                    <h4 class="mb-0"><h4>

                                     

                                </div>
                            </div>
                        </div>
                        <!-- end page title -->

                         

                     

                        <!-- Start Form Sizing -->
                        <div class="row">
                            <div class="col-lg-12">
                                <div class="card">
                                    <div class="card-body">
                                        <h4 class="card-title">Alumni Form</h4>
                                        
                                        <form action="alumniprocess.py" method="post">
                                            <div class="row align-items-start">
        
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">User ID</label>
                                                        <input class="form-control form-control-sm" type="number" id="user_id" style="border:1px solid black !important;" name="user_id">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Full Name</label>
                                                        <input class="form-control form-control-sm" type="text" id="full_name" style="border:1px solid black !important;" name="full_name">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Email</label>
                                                        <input class="form-control form-control-sm" type="email" id="email" style="border:1px solid black !important;" name="email">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Phone</label>
                                                        <input class="form-control form-control-sm" type="number" id="mobile_no" style="border:1px solid black !important;" name="mobile_no">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Graduation Year</label>
                                                        <input class="form-control form-control-sm" type="text" id="graduation_year" style="border:1px solid black !important;" name="graduation_year">
                                                    </div>
                                                </div>
                                                
                                                 <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Branch</label>
                                                        <input class="form-control form-control-sm" type="text" id="branch" style="border:1px solid black !important;" name="branch">
                                                    </div>
                                                </div>
                                                
                                                 <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Current Company</label>
                                                        <input class="form-control form-control-sm" type="text" id="current_company" style="border:1px solid black !important;" name="current_company">
                                                    </div>
                                                </div>
                                                
                                                 <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Current Designation</label>
                                                        <input class="form-control form-control-sm" type="text" id="current_designation" style="border:1px solid black !important;" name="current_designation">
                                                    </div>
                                                </div>
                                                
                                                 <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Linkedin Profile</label>
                                                        <input class="form-control form-control-sm" type="text" id="linkedin_profile" style="border:1px solid black !important;" name="linkedin_profile">
                                                    </div>
                                                </div>
                                                
                                                 <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Created At</label>
                                                        <input class="form-control form-control-sm" type="text" id="created_at" style="border:1px solid black !important;" name="created_at">
                                                    </div>
                                                </div>
                                            
                                            </div>
                                              <br>
                                                <button type="submit" class="btn btn-primary">Submit</button>
                                        </form>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <!-- End Form Sizing -->

                        
                          

                       
                        
                    </div> <!-- container-fluid -->
                </div>
                <!-- End Page-content -->
''')

import footer

        