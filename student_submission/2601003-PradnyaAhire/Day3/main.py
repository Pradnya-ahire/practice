from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class input(BaseModel):
    name : str
    email: EmailStr
    course: str

@app.get("/Health")
def health():
    return{
        "msg":"Everything is Fine"
    }



@app.get("/student")
def read():
    connection = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            db = "API"
    
        )
    print("Database Connected Successfully")
    cursor = connection.cursor(dictionary =True)
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()
    cursor.close()
    return students


@app.put("/student")
def update():
    connection = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            db = "API"
    
        )
    cursor = connection.cursor(dictionary =True)
    cursor.execute("UPDATE student SET email = 'abc123@gmail.com' WHERE id = 2")
    connection.commit()

    cursor.execute("SELECT * FROM student")

    students = cursor.fetchall()
    cursor.close()
    return students



@app.delete("/student")
def delete():
    connection = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            db = "API"
    
        )
    cursor = connection.cursor(dictionary =True)
    cursor.execute("DELETE from student WHERE id = 5")
    connection.commit()
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()
    cursor.close()
    return students


