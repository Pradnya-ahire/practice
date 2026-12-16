from fastapi import FastAPI
from pydantic import BaseModel ,EmailStr
import mysql.connector 

app = FastAPI()
class input(BaseModel):
    name:str
    email:EmailStr
    pswd:str


@app.post("/register")
def register(data:input):
   
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        db = "API"

    )
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM register WHERE email = %s",(data.email,))
    student = cursor.fetchone()

    if student:
        return "This Email is already Exists"
    
    cursor.execute("INSERT INTO register(name,email,pswd) VALUES (%s,%s,%s)",(data.name,data.email,data.pswd,))
    connection.commit()
    cursor.close()
    return "User Register successfully"
   
# @app.post("/login")
# def login():
#      connection = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="root",
#             db = "API"
    
#         )
#      cursor = connection.cursor()
    
#      cursor.execute("SELECT * FROM register WHERE email = %s",(data.email,))
#      student = cursor.fetchone()
    
#      if student:
#             return "This Email is already Exists"
        
#      cursor.execute("INSERT INTO register(name,email,pswd) VALUES (%s,%s,%s)",(data.name,data.email,data.pswd,))
       
    
#      connection.commit()
#      cursor.close()
#      return "User Login successfully"

@app.post("/login")
def login(data: input):

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="API"
    )

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM register WHERE email = %s AND pswd = %s",
        (data.email, data.pswd)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student:
        return "User Login Successfully"
   

    return "Invalid Email or Password"

