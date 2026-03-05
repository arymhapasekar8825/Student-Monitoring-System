#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n") 

alumnidata=cgi.FieldStorage()
# print(productdata)

user_id=alumnidata.getvalue('user_id')
full_name=alumnidata.getvalue('full_name')
email=alumnidata.getvalue('email')
mobile_no=alumnidata.getvalue('mobile_no')
graduation_year=alumnidata.getvalue('graduation_year')
branch=alumnidata.getvalue('branch')
current_company=alumnidata.getvalue('current_company')
current_designation=alumnidata.getvalue('current_designation')
linkedin_profile=alumnidata.getvalue('linkedin_profile')

print(user_id)
print(full_name)
print(email)
print(mobile_no)
print(graduation_year)
print(branch)
print(current_company)
print(current_designation)
print(linkedin_profile)


mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""INSERT INTO alumni(user_id,full_name,email,mobile_no,graduation_year,branch,current_company,current_designation,linkedin_profile) VALUES ('{user_id}','{full_name}','{email}','{mobile_no}','{graduation_year}','{branch}','{current_company}','{current_designation}','{linkedin_profile}')"""
mycursor.execute(query)
mydb.commit()
btn="""
<a href="alumnilist.py" > <button> Back to list Page </button> </a>"""
print(btn)