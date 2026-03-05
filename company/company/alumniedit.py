#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

Alumnidata=cgi.FieldStorage()

alumni_id=Alumnidata.getvalue("alumni_id")

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

mycursor=mydb.cursor(dictionary=True)

query=f"""select * FROM Alumni WHERE alumni_id ={alumni_id}"""

mycursor.execute(query)
myresult=mycursor.fetchone()
# print(myresult)


alumni=f'''
  <!DOCTYPE html>
<html lang="en">
<head>
  <title>Alumni Form</title>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</head>
<body>

<div class="container mt-4">
  <h2>Edit New Alumni</h2>
  <form action="alumniupdate.py" method="post">
    
    <div class="mb-3 mt-3">
      <label for="alumni_id">ID:</label>
      <input type="number" class="form-control" id="alumni_id" name="alumni_id" placeholder="Enter User ID " value="{myresult['alumni_id']}"required>
    </div>
    
    <div class="mb-3 mt-3">
      <label for="user_id">User ID:</label>
      <input type="number" class="form-control" id="user_id" name="user_id" placeholder="Enter User ID " value="{myresult['user_id']}"required>
    </div>

    <div class="mb-3">
      <label for="full_name">Full Name:</label>
      <input type="text" class="form-control" id="full_name" name="full_name" rows="3" placeholder="Enter Full Name" value="{myresult['full_name']}" required>
    </div>
    <div class="mb-3">
      <label for="email">Email:</label>
      <input type="email" class="form-control" id="email" name="email" placeholder="Enter Email" value="{myresult['email']}" required>
    </div>

    <div class="mb-3">
      <label for="mobile_no">Mobile No:</label>
      <input type="tel" class="form-control" id="mobile_no" name="mobile_no" pattern="[0-9]{10}" placeholder="Enter Phone No" value="{myresult['mobile_no']}" required>
    </div>

    <div class="mb-3">
      <label for="graduation_year">Graduation Year:</label>
      <input type="number" class="form-control" id="graduation_year" name="graduation_year" placeholder="Enter Graduation Year" value="{myresult['graduation_year']}" required>
    </div>
    
    <div class="mb-3">
      <label for="branch">Branch:</label>
      <input type="text" class="form-control" id="branch" name="branch" placeholder="Enter Branch " value="{myresult['branch']}" required>
    </div>
    
    <div class="mb-3">
      <label for="current_company">Current Company:</label>
      <input type="text" class="form-control" id="current_company" name="current_company" placeholder="Enter Company Name" value="{myresult['current_company']}" required>
    </div>
    
    <div class="mb-3">
      <label for="current_designation">Current Designation:</label>
      <input type="text" class="form-control" id="current_designation" name="current_designation" placeholder="Enter Current Designation" value="{myresult['current_designation']}" required>
    </div>
    
    
    <div class="mb-3">
      <label for="linkedin_profile">LinkedIn Profile:</label>
      <input type="url" class="form-control" id="linkedin_profile" name="linkedin_profile" placeholder="Enter Phone No" value="{myresult['linkedin_profile']}" required>
    </div>
    
    <button type="submit" class="btn btn-primary">Update</button>

  </form>
</div>

</body>
</html>

'''

print(alumni)
btn="""
<a href="alumnilist.py" > <button> Back to list Page </button> </a>"""
print(btn)
