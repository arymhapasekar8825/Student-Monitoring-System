#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

drivesdata=cgi.FieldStorage()
# print(productdata)

alumni_id=drivesdata.getvalue('alumni_id')
company_id=drivesdata.getvalue('company_id')
drive_date=drivesdata.getvalue('drive_date')
venue=drivesdata.getvalue('venue')
eligible_branches=drivesdata.getvalue('eligible_branches')
job_profile=drivesdata.getvalue('job_profile')
package_offered=drivesdata.getvalue('package_offered')
selection_process=drivesdata.getvalue('selection_process')


mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""UPDATE drives
SET company_id = '{company_id}',
    drive_date = '{drive_date}',
    venue = '{venue}',
    eligible_branches = '{eligible_branches}',
    job_profile = '{job_profile}',
    package_offered = '{package_offered}',
    selection_process = '{selection_process}'
WHERE alumni_id = {alumni_id};
"""
mycursor.execute(query)
mydb.commit()

print("Record Update Successfully!")
btn="""
<a href="driveslist.py" > <button> Back to list Page </button> </a>"""
print(btn)
js="""<script>
    alert("Data Updated!");
    window.location.href = "companylist.py";  // redirect after alert
</script>"""

print(js)