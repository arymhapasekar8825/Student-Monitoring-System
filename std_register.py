#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

# Get form data
form = cgi.FieldStorage()
student_name = form.getvalue("username")
email = form.getvalue("email")
password = form.getvalue("password")
contact=form.getvalue("contact")
role = "student"   # predefined & hidden (not shown in form)

# Connect to DB
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port=3307,
    database="tpm_system"
)
mycursor = mydb.cursor()

# Insert query
query = """INSERT INTO users (username, email, password,contact, role) 
           VALUES (%s, %s, %s, %s,%s)"""
values = (student_name, email, password,contact, role)

try:
    mycursor.execute(query, values)
    mydb.commit()
    print("<h3>✅ Student Registered Successfully!</h3>")
    print("Status: 302 Found")
    print("Location: dashboard.py\n\n")
except Exception as e:
    print("<h3>❌ Error:", str(e), "</h3>")
