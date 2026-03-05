#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

alumnidata=cgi.FieldStorage()
# print(productdata)

alumni_id=alumnidata.getvalue('alumni_id')
user_id=alumnidata.getvalue('user_id')
full_name=alumnidata.getvalue('full_name')
email=alumnidata.getvalue('email')
mobile_no=alumnidata.getvalue('mobile_no')
graduation_year=alumnidata.getvalue('graduation_year')
branch=alumnidata.getvalue('branch')
current_company=alumnidata.getvalue('current_company')
current_designation=alumnidata.getvalue('current_designation')
linkedin_profile=alumnidata.getvalue('linkedin_profile')


mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""UPDATE alumni
SET user_id = '{user_id}',
    full_name = '{full_name}',
    email = '{email}',
    mobile_no = '{mobile_no}',
    graduation_year = '{graduation_year}',
    branch = '{branch}',
    current_company = '{current_company}',
    current_designation = '{current_designation}',
    linkedin_profile = '{linkedin_profile}'
WHERE alumni_id = {alumni_id};
"""
mycursor.execute(query)
mydb.commit()

print("Record Update Successfully!")
btn="""
<a href="alumnilist.py" > <button> Back to list Page </button> </a>"""
print(btn)