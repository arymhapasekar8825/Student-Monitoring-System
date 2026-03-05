#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

productdata=cgi.FieldStorage()

company_id=productdata.getvalue("company_id")

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

mycursor=mydb.cursor(dictionary=True)

query=f"""select * FROM companies WHERE company_id ={company_id}"""

mycursor.execute(query)
myresult=mycursor.fetchone()
# print(myresult)

import header


print(f'''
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
                                        <h4 class="card-title">Edit Company Form</h4>
                                        
                                      <form action="companyupdate.py" method="post">
                                            <div class="row align-items-start">
                                             <div class="col-lg-6">
      <label for="company_id">ID:</label>
      <input type="number" class="form-control" id="company_id" name="company_id" style="border:1px solid black !important;"  placeholder="Enter ID" value="{myresult['company_id']}" required readonly >
    </div>
      
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Company Name</label>
                                                        <input class="form-control form-control-sm" type="text" id="company_name" style="border:1px solid black !important;" name="company_name" value="{myresult['company_name']}"required>
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Name</label>
                                                        <input class="form-control form-control-sm" type="text" id="hr_name" style="border:1px solid black !important;" name="hr_name" value="{myresult['hr_name']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Email</label>
                                                        <input class="form-control form-control-sm" type="text" id="hr_email" style="border:1px solid black !important;" name="hr_email" value="{myresult['hr_email']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Phone</label>
                                                        <input class="form-control form-control-sm" type="numaber" id="hr_phone" style="border:1px solid black !important;" name="hr_phone" value="{myresult['hr_phone']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Website</label>
                                                        <input class="form-control form-control-sm" type="text" id="company_website" style="border:1px solid black !important;" name="company_website"  value="{myresult['company_website']}">
                                                    </div>
                                                </div>
                                            
                                            </div>
                                              <br>
                                                 <button type="submit" class="btn btn-primary">Update</button>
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

