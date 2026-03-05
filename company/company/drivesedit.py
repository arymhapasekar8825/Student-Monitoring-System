#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

productdata=cgi.FieldStorage()

drives_id=productdata.getvalue("drives_id")

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

mycursor=mydb.cursor(dictionary=True)

query=f"""select * FROM drives WHERE drives_id ={drives_id}"""

mycursor.execute(query)
myresult=mycursor.fetchone()
# print(myresult)


drives=f'''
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
  <form action="drivesupdate.py" method="post">
   
     <div class="mb-3 mt-3">
      <label for="drives_id">Drives ID:</label>
      <input type="number" class="form-control" id="drives_id" name="drives_id" placeholder="Enter ID" value="{myresult['drives_id']}" required readonly >
    </div>
   
    <div class="mb-3 mt-3">
      <label for="company_id">ID:</label>
      <input type="number" class="form-control" id="company_id" name="company_id" placeholder="Enter ID" value="{myresult['company_id']}" required readonly >
    </div>
    
    <div class="mb-3 mt-3">
      <label for="drive_date">Drive Date:</label>
      <input type="date" class="form-control" id="drive_date" name="drive_date" placeholder="Enter Company name" value="{myresult['drive_date']}"required>
    </div>

    <div class="mb-3">
      <label for="venue">Venue:</label>
      <input type="text" class="form-control" id="venue" name="venue" rows="3" placeholder="Enter HR Name" required ">{myresult['venue']}"required">
    </div>
    <div class="mb-3">
      <label for="eligible_branches">Eligible Branches:</label>
      <input type="text" step="0.01" class="form-control" id="eligible_branches" name="eligible_branches" placeholder="Enter Email" value="{myresult['eligible_branches']}" required>
    </div>

    <div class="mb-3">
      <label for="job_profile">Job Profile:</label>
      <input type="text" class="form-control" id="job_profile" name="job_profile" placeholder="Enter Phone No" value="{myresult['job_profile']}" required>
    </div>

    <div class="mb-3">
      <label for="package_offered">Package Offered:</label>
      <input type="number" class="form-control" id="package_offered" name="package_offered" placeholder="Enter Website " value="{myresult['package_offered']}" required>
    </div>

    <div class="col-lg-6">
       <label class="form-label" for="form-lg-input">Selection Process</label>
       <input class="form-control form-control-sm" rows="3" id="selection_process" style="border:1px solid black !important;" name="selection_process"></textarea>
    </div>

    <button type="submit" class="btn btn-primary">Update</button>

  </form>
</div>

</body>
</html>

'''

# print(drives)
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
                                        <h4 class="card-title">Drives Form</h4>
                                        
                                        <form action="drivesupdate.py" method="post">
                                            <div class="row align-items-start">

                                                <div class="mb-3 mt-3">
      <label for="drives_id">Drives ID:</label>
      <input type="number" class="form-control" id="drives_id" name="drives_id" placeholder="Enter ID" value="{myresult['drives_id']}" required readonly >
    </div>
    
                                                <div class="col-lg-6">
                                                    <div class="">
                                                             <label class="form-label">Select Company</label>
                                                            <input class="form-control form-control-sm" type="number" id="company_id" name='company_id' placeholder="Enter Company ID" style="border:1px solid black !important;" value="{myresult['company_id']}" >
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Drive Date</label>
                                                        <input class="form-control form-control-sm" type="date" id="drive_date" style="border:1px solid black !important;" name='drive_date' value="{myresult['drive_date']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Venue</label>
                                                        <input class="form-control form-control-sm" type="text" id="venue" style="border:1px solid black !important;" name='venue'value="{myresult['venue']}"">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Eligible Branches</label>
                                                        <input class="form-control form-control-sm" type="text" id="eligible_branches" style="border:1px solid black !important;" name='eligible_branches' value="{myresult['eligible_branches']}">
                                                    </div>
                                                </div>

                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Job Profile</label>
                                                        <input class="form-control form-control-sm" type="text" id="job_profile" style="border:1px solid black !important;" name='job_profile' value="{myresult['job_profile']}">
                                                    </div>
                                                </div>
                                                
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Package Offered</label>
                                                        <input class="form-control form-control-sm" step="0.01" type="number" id="package_offered" style="border:1px solid black !important;" name='package_offered'value="{myresult['package_offered']}">
                                                    </div>
                                                </div>
                                                
                                                <div class="col-lg-6">
                                                    <div class="">
                                                        <label class="form-label" for="form-lg-input">Selection Process</label>
                                                        <input class="form-control form-control-sm" rows="3" id="selection_process" style="border:1px solid black !important;" name='selection_process' value="{myresult['selection_process']}"></textarea>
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

