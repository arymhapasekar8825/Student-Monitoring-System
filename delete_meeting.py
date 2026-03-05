#!C:/Python310/python.exe

import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()
meeting_id = form.getvalue("id")

if meeting_id:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
    port=3307,
    database="profile_db"
    )

    cursor = conn.cursor()

    try:
        # Start Transaction

        # 1️⃣ Delete related students first
        cursor.execute(
            "DELETE FROM meeting_students WHERE meeting_id = %s",
            (meeting_id,)
        )

        # 2️⃣ Delete meeting
        cursor.execute(
            "DELETE FROM meetings WHERE meeting_id = %s",
            (meeting_id,)
        )

        conn.commit()

        message = "Meeting and related students deleted successfully."

    except Exception as e:
        conn.rollback()
        message = f"Error: {str(e)}"

    cursor.close()
    conn.close()
else:
    message = "Invalid meeting ID."

print(f"""
<script>
    alert("{message}");
    window.location.href = "meeting_list.py";
</script>
""")