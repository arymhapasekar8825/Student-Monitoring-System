#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

alumnidata=cgi.FieldStorage()

alumni_id=alumnidata.getvalue("alumni_id")

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""DELETE FROM alumni WHERE alumni_id ={alumni_id}"""
mycursor.execute(query)
mydb.commit()
print("Your Data Delete Successfully")

btn=f'''<a href="alumnilist.py"><button>Back to the page</button></a>'''
print(btn)