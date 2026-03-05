#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

testimonialdata=cgi.FieldStorage()
# print(productdata)

testimonial_id =testimonialdata.getvalue('testimonial_id ')
alumni_id=testimonialdata.getvalue('alumni_id')
message=testimonialdata.getvalue('message')
created_at=testimonialdata.getvalue('created_at')
status=testimonialdata.getvalue('status')

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""UPDATE testimonial
SET alumni_id = '{alumni_id}',
    message = '{message}',
    created_at = '{created_at}',
    status = '{status}'
WHERE testimonial_id = {testimonial_id};
"""
mycursor.execute(query)
mydb.commit()

print("Record Update Successfully!")
btn="""
<a href="testimoniallist.py" > <button> Back to list Page </button> </a>"""
print(btn)