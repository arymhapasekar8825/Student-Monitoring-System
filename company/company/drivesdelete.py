#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

drivesdata=cgi.FieldStorage()

drives_id=drivesdata.getvalue("drives_id")

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""DELETE FROM drives WHERE drives_id ={drives_id}"""
mycursor.execute(query)
mydb.commit()
print("Your Data Delete Successfully")

btn=f'''<a href="driveslist.py"><button>Back to the page</button></a>'''
print(btn)