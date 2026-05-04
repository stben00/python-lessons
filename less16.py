import sqlite3
conn  = sqlite3.connect("test.db") # Connect() - это созздает или подключаеть к базе
cursor = conn.cursor()# coursor() - для выполнение запросов

def create_table():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users(
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT NOT NULL,
        password TEXT NOT NULL
            )
    ''')
    conn.commit()



def insert_user(users):
    cursor.executemany("""
    INSERT INTO users(username, email,password)VALUES (?,?,?)
    """,(users))
    conn.commit()

create_table()
insert_user([("ben","bekzat","0909"),("ben", "Ben2","8989"), ("Bekzat","Bekzat123", "5678")])
conn.close()