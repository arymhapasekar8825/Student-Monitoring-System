#!C:\Python310\python.exe
import cgi
import cgitb
from dbconnect import get_db_connection

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()

student_id = form.getvalue("student_id")
msbte_result = form.getvalue("msbte_result")
confidence = form.getvalue("confidence")
morale = form.getvalue("morale")
communication_skills = form.getvalue("communication_skills")
other_skills = form.getvalue("other_skills")

db = get_db_connection()
cursor = db.cursor()

# Check if record exists
cursor.execute("""
SELECT progress_id FROM sem4progress
WHERE student_id=%s
""", (student_id,))

exists = cursor.fetchone()

if exists:
    cursor.execute("""
    UPDATE sem4progress SET
        msbte_result=%s,
        confidence=%s,
        morale=%s,
        communication_skills=%s,
        other_skills=%s
    WHERE student_id=%s
    """, (msbte_result, confidence, morale,
          communication_skills, other_skills, student_id))
else:
    cursor.execute("""
    INSERT INTO sem4progress
    (student_id, msbte_result, confidence, morale, communication_skills, other_skills)
    VALUES (%s,%s,%s,%s,%s,%s)
    """, (student_id, msbte_result, confidence,
          morale, communication_skills, other_skills))

db.commit()

print(f"<script>alert('Semester 1 Progress Saved Successfully');window.location='sem4progress.py?student_id={student_id}';</script>")