import sqlite3

conn = sqlite3.connect("testnew.db")  # создает или подключается к базе
cursor = conn.cursor()  # для выполнения SQL-запросов


def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()


def insert_user(users, email, password, age):
    try:
        cursor.executemany("""
        INSERT INTO users (username, email, password) VALUES (?, ?, ?)
        """, (users, email, password, age))
        conn.commit()
    except sqlite3.InternalError:
        print("Такой gmail сушествует ")


def update_users(password, username, email):
    cursor.execute("""
    UPDATE users SET password = ? WHERE username = ? AND email = ?
    """, (password, username, email))  # UPDATE обновитт все записи с заданым username
    conn.commit()


def delete_users(email):
    cursor.execute("""
    DELETE FROM users WHERE email = ? 
    """, (email,))


def filt_users(age, username):
    cursor.execute("""
        SELECT * FROM users WHERE age  > ?  OR username = ? 

    """, (age, username,))

    conn.commit()

def sort_data():
    cursor.execute("""
        SELECT * FROM users ORDER BY age DECS, username ASC LIMIT 10
        
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row)


def group_data():
    cursor.execute("""
        SELECT  age, AVG(age) FROM users GROUP BY age
        
    """)

#COUNT - КОЛИЧЕСТВО
#SUM - Cумма
#AVG - середина значение
rows = cursor.fetchall()
for row in rows:
    print(row)

create_table()
insert_user([("Ben1", "ben1@gmail.com", "ben9898", 9)])
insert_user([("Ben2", "ben2@gmail.com", "ben9898", 13)])
insert_user([("Ben3", "ben3@gmail.com", "ben9898", 18)])
insert_user([("Ben4", "ben4@gmail.com", "ben9898", 11)])
insert_user([("Ben5", "ben5@gmail.com", "ben9898", 13)])
update_users([("new_password", "BEN-new", "ben@gmail.com")])
group_data()
sort_data()
conn.close()
