#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n") 

companydata=cgi.FieldStorage()
# print(productdata)

company_id=companydata.getvalue('company_id')
company_name=companydata.getvalue('company_name')
hr_name=companydata.getvalue('hr_name')
hr_email=companydata.getvalue('hr_email')
hr_phone=companydata.getvalue('hr_phone')
company_website=companydata.getvalue('company_website')

#print(company_id)
#print(company_name)
#print(hr_name)
#print(hr_email)
#print(hr_phone)
#print(company_website)

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""INSERT INTO companies(company_name,hr_name,hr_email,hr_phone,company_website) VALUES ('{company_name}','{hr_name}','{hr_email}','{hr_phone}','{company_website}')"""
mycursor.execute(query)
mydb.commit()
btn="""
<a href="companylist.py" > <button> Back to list Page </button> </a>"""
print(btn)