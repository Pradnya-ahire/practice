from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector


app = FastAPI()

class input(BaseModel):
    name:str
    email:EmailStr
    course:str

@app.get("/")
def health():
    return{
            "message":"Everything is Fine"
    }
     
@app.post("/insert")
def insert(data:input):
    connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="API"
        )
    
    print("Database Connected Successfully")
    
    cursor = connection.cursor()
    
    query = """
        INSERT INTO Student(name, email, course)
        VALUES (%s, %s, %s)
        """
    
    values = (data.name, data.email, data.course)
    
    cursor.execute(query, values)
    
    connection.commit()
    
    print("Student Added Successfully")
    
    cursor.close()
    connection.close()
    
    return{
        "result":"Student Added Successfully"

    }

    