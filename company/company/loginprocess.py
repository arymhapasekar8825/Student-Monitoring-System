#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

logindata=cgi.FieldStorage()
# print(logindata)

userpassword=logindata.getvalue('userpassword')
email=logindata.getvalue('email')

html='<br>'

# print("Password=" +userpassword)
print(html)
# print("Email=" +email)



mydb=mysql.connector.connect(host="localhost",user="root",password='',database="ecommerce_db")
mycursor=mydb.cursor(dictionary=True)

query=f"select * from adminlogin where email='{email}' AND password='{userpassword}'"
mycursor.execute(query)
myresult=mycursor.fetchone()
# print(myresult)

if mycursor.rowcount==1:
    print('''
    <script>
      alert("Login Sucessfully");
      location.href="dashboard.py";
      </script>
      ''')
else:
    print('''
<script>
      alert("Login Failed");
      location.href="login.py";
      </script>
      ''')