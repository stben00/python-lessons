# import sqlite3
# #1) Подключаем к базе данных
# #Если файла "all.db" нет то создаться автоматический
# conn = sqlite3.connect("all.db")
#
#
# #2) Создаем "курсор"
# # Cursor - это инструмент, которым мы отправляем SQL - команды в базу
# cursor = conn.cursor()
#
# def create_table():
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS users(
#             id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
#             username TEXT NOT NULL,
#             email TEXT NOT NULL UNIQUE,
#             password TEXT NOT NULL,
#             age INTEGER NOT NULL
#             s
#
#         )
#     """)
# # ✅ 3) Создаём таблицу users (если её ещё нет)
# # IF NOT EXISTS = "если таблицы нет, создай; если есть — не трогай"
#
#     conn.commit()
#     # ✅ 4) commit() = сохранить изменения
#     # Без commit таблица может не сохраниться
#     create_table()
# def insert_user(username,email,password,age):
#     # ✅ 5) Вставляем одного пользователя в таблицу
#     # (?,?,?,?) — это "места" куда подставятся значения (защита от SQL-инъекций)
#
#     try:
#         cursor.execute("""
#             INSERT INTO users(username,email,password,age)
#             VALUES (?,?,?,?)
#         """,(username,email,password,age))
#
#         # ✅ Сохраняем добавление
#         conn.commit()
#         print("Добавлен пользователь:", username,email)
#
#     # ❗ Если email уже есть в базе (UNIQUE) → будет IntegrityError
#     except sqlite3.IntegrityError:
#         print("Такой Email уже существует:", email)
#
#
# #✅ 6) Обновляем пароль пользователя
# # WHERE = условие: кого именно обновлять
#
# def update_users(new_password,username,email):
#     cursor.execute("""
#         UPDATE users SET password = ?
#         WHERE  username = ? AND email = ?
#
#     """, (new_password,username,email))
#     # ✅ commit() — чтобы сохранить обновление
#     conn.commit()
#
#     # rowcount показывает сколько строк реально изменилось
#     # Если 0 — значит такого пользователя не нашли
#
#
#     print("Обновлено строк: ", cursor.rowcount)
#
# def delete_user(email):
#     # ✅ 7) Удаляем пользователя по email
#     cursor.execute("""
#         DELETE FROM users WHERE email = ?
#     """,(email,))
#
#
#     # ✅ commit() — чтобы удаление сохранилось
#     conn.commit()
#     print("Удалено строк:", cursor.rowcount)
#
#
#
# def show_all():
#     # ✅ 8) Получаем всех пользователей из таблицы
#     # SELECT = выбрать данные
#
#     cursor.execute("""
#         SELECT id,username,email,password , age FROM users
#     """)
#
#     # fetchall() забирает все найденные строки из результата
#
#     rows = cursor.fetchall()
#     if not rows:
#         print("-- Пусто -- ")
#         return
#
#     # Печатаем каждую строку
#     for row in rows:
#         print(row)
#
# #Создаем таблицу
# create_table()
# insert_user("09BEn"," ben@gmail.com","ben20040407",22)
# update_users("Bet20040407", "Ben", "bekzat@gmail.com")
# show_all()
# conn.close()
# print("База закрыта ")



import sqlite3

conn = sqlite3.connect("all.db")
cursor = conn.cursor()

def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()

def insert_user(username, email, password, age):
    try:
        cursor.execute("""
            INSERT INTO users(username, email, password, age)
            VALUES (?, ?, ?, ?)
        """, (username, email, password, age))
        conn.commit()
        print("✅ Добавлен пользователь:", username, email)
    except sqlite3.IntegrityError:
        print("⚠️ Такой Email уже существует:", email)

def update_users(new_password, username, email):
    cursor.execute("""
        UPDATE users SET password = ?
        WHERE username = ? AND email = ?
    """, (new_password, username, email))
    conn.commit()
    print("✅ Обновлено строк:", cursor.rowcount)

def show_all():
    cursor.execute("SELECT id, username, email, password, age FROM users")
    rows = cursor.fetchall()
    print("\n📋 USERS:")
    if not rows:
        print("-- Пусто --")
        return
    for row in rows:
        print(row)

# ✅ Сначала создаём таблицу
create_table()

# ⚠️ убрал пробел в email (у тебя было " ben@gmail.com")
insert_user("09BEn", "ben@gmail.com", "ben20040407", 22)

# ⚠️ Чтобы update сработал, нужно обновлять того, кто реально существует:
update_users("Bet20040407", "09BEn", "ben@gmail.com")

show_all()

conn.close()
print("✅ База закрыта")