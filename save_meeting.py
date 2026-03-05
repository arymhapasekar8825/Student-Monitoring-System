#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()

meeting_date = form.getvalue("meeting_date")
points_discussed = form.getvalue("points_discussed")
suggestions = form.getvalue("suggestions")

# Collect selected student IDs
student_ids = []

for i in range(1, 16):
    sid = form.getvalue(f"student{i}")
    if sid and sid.strip() != "":
        student_ids.append(sid)

# Connect MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port=3307,
    database="profile_db"
)

cursor = conn.cursor()

try:
    # 1️⃣ Insert Meeting
    cursor.execute("""
        INSERT INTO meetings (meeting_date, points_discussed, suggestions)
        VALUES (%s, %s, %s)
    """, (meeting_date, points_discussed, suggestions))

    meeting_id = cursor.lastrowid

    # 2️⃣ Insert Selected Students
    for sid in student_ids:
        cursor.execute("""
            INSERT INTO meeting_students (meeting_id, student_id)
            VALUES (%s, %s)
        """, (meeting_id, sid))

    conn.commit()

    message = "Meeting saved successfully."

except Exception as e:
    conn.rollback()
    message = f"Database Error: {str(e)}"

cursor.close()
conn.close()

print(f"""
<script>
    alert("{message}");
    window.location.href = "meeting_list.py";
</script>
""")