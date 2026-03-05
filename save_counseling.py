#!C:/Python310/python.exe
import cgi
import cgitb
from dbconnect import get_db_connection

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()

student_id = form.getvalue("student")
counseling_date = form.getvalue("counseling_date")
academic_problem = form.getvalue("academic_problem")
personal_problem = form.getvalue("personal_problem")
suggestion = form.getvalue("suggestion")

if not student_id:
    print("<script>alert('Please select a student'); window.history.back();</script>")
    exit()

db = get_db_connection()
cursor = db.cursor()

try:
    cursor.execute("""
        INSERT INTO counseling 
        (student_id, counseling_date, academic_problem, personal_problem, suggestion)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        student_id,
        counseling_date,
        academic_problem,
        personal_problem,
        suggestion
    ))

    db.commit()
    message = "Counseling record saved successfully."

except Exception as e:
    db.rollback()
    message = f"Database Error: {str(e)}"

cursor.close()
db.close()

print(f"""
<script>
    alert("{message}");
    window.location.href = "counseling_list.py";
</script>
""")