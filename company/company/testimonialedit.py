#!C:/Python310/python.exe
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


company=f'''
  <!DOCTYPE html>
<html lang="en">
<head>
  <title>Company Form</title>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</head>
<body>

<div class="container mt-4">
  <h2>Edit New Company</h2>
  <form action="companyupdate.py" method="post">
   
    <div class="mb-3 mt-3">
      <label for="company_id">ID:</label>
      <input type="number" class="form-control" id="company_id" name="company_id" placeholder="Enter ID" value="{myresult['company_id']}" required readonly >
    </div>
    
    <div class="mb-3 mt-3">
      <label for="company_ame">Company Name:</label>
      <input type="text" class="form-control" id="company_name" name="company_name" placeholder="Enter Company name" value="{myresult['company_name']}"required>
    </div>

    <div class="mb-3">
      <label for="hr_name">Name:</label>
      <textarea class="form-control" id="hr_name" name="hr_name" rows="3" placeholder="Enter HR Name" required ">{myresult['hr_name']}</textarea>
    </div>
    <div class="mb-3">
      <label for="hr_email">Email:</label>
      <input type="text" step="0.01" class="form-control" id="hr_email" name="hr_email" placeholder="Enter Email" value="{myresult['hr_email']}" required>
    </div>

    <div class="mb-3">
      <label for="hr_phone">Phone:</label>
      <input type="number" class="form-control" id="hr_phone" name="hr_phone" placeholder="Enter Phone No" value="{myresult['hr_phone']}" required>
    </div>

<div class="mb-3">
      <label for="company_website">Website:</label>
      <input type="text" class="form-control" id="company_website" name="company_website" placeholder="Enter Website " value="{myresult['company_website']}" required>
    </div>


    <button type="submit" class="btn btn-primary">Update</button>

  </form>
</div>

</body>
</html>

'''

#print(company)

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
                                        <h4 class="card-title">Company Form</h4>
                                        
                                         <form action="companyupdate.py" method="post">
                                            <div class="row align-items-start">
        
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Testimonial ID:</label>
                                                        <input class="form-control form-control-sm" type="number" id="testimonial_id" style="border:1px solid black !important;" name="testimonial_id" value="{myresult['testimonial_id']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Alumni ID:</label>
                                                        <input class="form-control form-control-sm" type="number" id="alumni_id" style="border:1px solid black !important;" name="alumni_id" value="{myresult['alumni_id']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Message:</label>
                                                        <input class="form-control form-control-sm" type="text" id="message" style="border:1px solid black !important;" name="message" value="{myresult['message']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Created At:</label>
                                                        <input class="form-control form-control-sm" type="text" id="created_at" style="border:1px solid black !important;" name="created_at" value="{myresult['created_at']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Status:</label>
                                                        <input class="form-control form-control-sm" type="text" id="" style="border:1px solid black !important;" name="status" value="{myresult['status']}">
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

