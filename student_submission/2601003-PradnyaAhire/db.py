import mysql.connector



connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="API"
)

print("Database Connected Successfully")

# cursor = connect.cursor()

# query = """
# INSERT INTO Student(name, email, course)
# VALUES (%s, %s, %s)
# """

# values = ("Rahul", "rahul30@gmail.com", "MCA")

# cursor.execute(query, values)

# connect.commit()

# print("Student Added Successfully")

# cursor.close()
# connect.close()
