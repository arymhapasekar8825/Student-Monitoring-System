#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n") 

drivesdata=cgi.FieldStorage()
# print(productdata)

company_id=drivesdata.getvalue('company_id')
drive_date=drivesdata.getvalue('drive_date')
venue=drivesdata.getvalue('venue')
eligible_branches=drivesdata.getvalue('eligible_branches')
job_profile=drivesdata.getvalue('job_profile')
package_offered=drivesdata.getvalue('package_offered')
selection_process=drivesdata.getvalue('selection_process')

print(company_id)
print(drive_date)
print(venue)
print(eligible_branches)
print(job_profile)
print(package_offered)
print(selection_process)

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""INSERT INTO drives(company_id,drive_date,venue,eligible_branches,job_profile,package_offered,selection_process) VALUES = ('{company_id}','{drive_date}','{venue}','{eligible_branches}','{job_profile}','{package_offered}','{selection_process}')"""
mycursor.execute(query)
mydb.commit()
btn="""
<a href="driveslist.py" > <button> Back to list Page </button> </a>"""
print(btn)