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
                                        <h4 class="card-title">Drives Form</h4>
                                        
                                        <form action="drivesprocess.py" method="post">
                                            <div class="row align-items-start">
        
                                                <div class="col-lg-6">
                                                    <div class="">
                                                             <label class="form-label">Select Company</label>
                                                            <input class="form-control form-control-sm" type="number" id="company_id" name='company_id' placeholder="Enter Company ID" style="border:1px solid black !important;">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Drive Date</label>
                                                        <input class="form-control form-control-sm" type="date" id="drive_date" style="border:1px solid black !important;" name='drive_date'>
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Venue</label>
                                                        <input class="form-control form-control-sm" type="text" id="venue" style="border:1px solid black !important;" name='venue'>
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Eligible Branches</label>
                                                        <input class="form-control form-control-sm" type="text" id="eligible_branches" style="border:1px solid black !important;" name='eligible_branches'>
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Job Profile</label>
                                                        <input class="form-control form-control-sm" type="text" id="job_profile" style="border:1px solid black !important;" name='job_profile'>
                                                    </div>
                                                </div>
                                                
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Package Offered</label>
                                                        <input class="form-control form-control-sm" step="0.01" type="number" id="package_offered" style="border:1px solid black !important;" name='package_offered'>
                                                    </div>
                                                </div>
                                                
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Selection Process</label>
                                                        <input class="form-control form-control-sm" rows="3" id="selection_process" style="border:1px solid black !important;" name='selection_process'></textarea>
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

        