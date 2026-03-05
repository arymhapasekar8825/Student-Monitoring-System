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
                                        <h4 class="card-title">Company Form</h4>
                                        
                                        <form action="companyprocess.py" method="post">
                                            <div class="row align-items-start">
        
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Testimonial ID:</label>
                                                        <input class="form-control form-control-sm" type="number" id="testimonial_id" style="border:1px solid black !important;" name="testimonial_id">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Alumni ID:</label>
                                                        <input class="form-control form-control-sm" type="number" id="alumni_id" style="border:1px solid black !important;" name="alumni_id">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Message:</label>
                                                        <input class="form-control form-control-sm" type="text" id="message" style="border:1px solid black !important;" name="message">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Created At:</label>
                                                        <input class="form-control form-control-sm" type="text" id="created_at" style="border:1px solid black !important;" name="created_at">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Status:</label>
                                                        <input class="form-control form-control-sm" type="text" id="" style="border:1px solid black !important;" name="status">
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

        