import mysql.connector
from mysql.connector import Error
from tkinter import messagebox

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345679",
            database="quanlynongduoc"
        )
        return conn
    except Error as e:
        print("Lỗi kết nối MySQL:", e)
        return None

def connect_mysql(self):
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345679",  
        database="quanynongduoc"
    )
