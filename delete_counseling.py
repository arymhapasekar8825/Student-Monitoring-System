#!C:/Python310/python.exe

import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()
counseling_id = form.getvalue("id")

if counseling_id:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        port=3307,
    database="profile_db"
    )

    cursor = conn.cursor()

    delete_query = "DELETE FROM counseling WHERE counseling_id = %s"
    cursor.execute(delete_query, (counseling_id,))
    conn.commit()

    cursor.close()
    conn.close()

# Redirect back to list page
print("""
<script>
    alert("Counseling record deleted successfully.");
    window.location.href = "counseling_list.py";
</script>
""")