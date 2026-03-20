import sqlite3

conn = sqlite3.connect("SmartCampusAI.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO users (name, email, password, role, department)
VALUES (?, ?, ?, ?, ?)
""", ("Vishakha", "vishakha@student.com", "1234", "student", "AIML"))

conn.commit()
conn.close()

print("User added successfully!")
