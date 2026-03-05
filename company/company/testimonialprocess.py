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


print(testimonial_id)
print(alumni_id)
print(message)
print(created_at)
print(status)

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""INSERT INTO testimonial(alumni_id,message,created_at,status) VALUES ('{alumni_id}','{message}','{created_at}','{status}')"""
mycursor.execute(query)
mydb.commit()
btn="""
<a href="testimoniallist.py" > <button> Back to list Page </button> </a>"""
print(btn)