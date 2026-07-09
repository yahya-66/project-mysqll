import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="pythonuser",
    password="Yahya18+",
    database="perpustakaan"  
)

cursor = db.cursor()