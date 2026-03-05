#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")

companydata=cgi.FieldStorage()

company_id=companydata.getvalue("company_id")

mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor()

query=f"""DELETE FROM companies WHERE company_id ={company_id}"""
mycursor.execute(query)
mydb.commit()
print("Your Data Delete Successfully")

btn=f'''<a href="companylist.py"><button>Back to the page</button></a>'''
print(btn)