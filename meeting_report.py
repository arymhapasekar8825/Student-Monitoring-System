import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # Change if needed
    port=3307,
    database="profile_db"
)


cursor = conn.cursor()

print("\n===== STUDENT MEETING REPORT SYSTEM =====\n")

# 1️⃣ Create Meeting (Only Date First)
meeting_date = input("Enter Meeting Date (YYYY-MM-DD): ")

create_meeting_query = """
INSERT INTO meetings (meeting_date)
VALUES (%s)
"""

cursor.execute(create_meeting_query, (meeting_date,))
conn.commit()

meeting_id = cursor.lastrowid
print(f"\nMeeting Created Successfully! Meeting ID: {meeting_id}")

# 2️⃣ Add Students (Maximum 15)
print("\nAdd Student Names (Maximum 15)")
print("Type 'stop' to finish early.\n")

count = 0

while count < 15:
    name = input(f"Enter Student {count+1} Name: ")

    if name.lower() == "stop":
        break

    insert_student_query = """
    INSERT INTO meeting_students (meeting_id, student_name)
    VALUES (%s, %s)
    """

    cursor.execute(insert_student_query, (meeting_id, name))
    conn.commit()

    count += 1

print(f"\nTotal Students Added: {count}")

# 3️⃣ Now Add Meeting Details
print("\nEnter Meeting Details")

points_discussed = input("Enter Points Discussed:\n")
suggestions = input("Enter Suggestions from Students:\n")

update_meeting_query = """
UPDATE meetings
SET points_discussed = %s,
    suggestions = %s
WHERE meeting_id = %s
"""

cursor.execute(update_meeting_query, (points_discussed, suggestions, meeting_id))
conn.commit()

print("\nMeeting Report Completed Successfully!")

cursor.close()
conn.close()