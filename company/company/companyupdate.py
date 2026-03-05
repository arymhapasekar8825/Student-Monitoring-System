#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

productdata=cgi.FieldStorage()
# print(productdata)

company_id=productdata.getvalue('company_id')
company_name=productdata.getvalue('company_name')
hr_name=productdata.getvalue('hr_name')
hr_email=productdata.getvalue('hr_email')
hr_phone=productdata.getvalue('hr_phone')
company_website=productdata.getvalue('company_website')


mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""UPDATE companies
SET company_name = '{company_name}',
    hr_name = '{hr_name}',
    hr_email = '{hr_email}',
    company_website = '{company_website}'
WHERE company_id = {company_id};
"""
mycursor.execute(query)
mydb.commit()

print("Record Update Successfully!")
btn="""
<a href="companylist.py" > <button> Back to list Page </button> </a>"""
print(btn)
js="""<script>
    alert("Data Updated!");
    window.location.href = "companylist.py";  // redirect after alert
</script>"""

print(js)