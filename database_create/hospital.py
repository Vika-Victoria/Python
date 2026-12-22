# Додаткове завдання. База даних «Лікарня»
# Створіть базу hospital.db з інформацією про обстеження, які проводяться в лікарні. У ній 5
# таблиць. Назви таблиць і стовпців — англійською в snake_case.
# Відділення (departments)
# Стовпець Вимоги
# id ціле, автоприріст, первинний ключ
# building корпус; ціле, обов’язкове, від 1 до 5
# financing фонд фінансування; грошове, обов’язкове, не менше 0, за замовчуванням
# 0
# name назва; до 100 символів, обов’язкова, не порожня, унікальна
# Захворювання (diseases)
# Стовпець Вимоги
# id ціле, автоприріст, первинний ключ
# name назва; до 100 символів, обов’язкова, не порожня, унікальна
# severity ступінь тяжкості; ціле, обов’язкове, не менше 1, за замовчуванням 1
# Лікарі (doctors)
# Стовпець Вимоги
# id ціле, автоприріст, первинний ключ
# name ім’я; текст, обов’язкове, не порожнє
# surname прізвище; текст, обов’язкове, не порожнє
# phone телефон; рівно 10 символів, може бути порожнім (NULL)
# salary ставка; грошове, обов’язкове, більше 0
# Обстеження (examinations)
# Стовпець Вимоги
# id ціле, автоприріст, первинний ключ
# name назва; до 100 символів, обов’язкова, не порожня, унікальна
# day_of_week день тижня; ціле, обов’язкове, від 1 до 7
# start_time час початку; обов’язковий, від 8:00 до 18:00
# end_time час завершення; обов’язковий, більший за час початку
# Палати (wards)
# Стовпець Вимоги
# id ціле, автоприріст, первинний ключ
# building корпус; ціле, обов’язкове, від 1 до 5
# floor поверх; ціле, обов’язкове, не менше 1
# name назва; до 20 символів, обов’язкова, не порожня, унікальна
# Додайте в кожну таблицю по 3 записи. Потім спробуйте порушити кожне обмеження (корпус 6,
# порожня назва, ставка 0, обстеження о 7:30 тощо) і запишіть у коментарях # , яку помилку
# повернула SQLite.



import sqlite3

connection = sqlite3.connect("hospital.db")
cursor = connection.cursor()

# departments
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    building INTEGER NOT NULL
        CHECK (building BETWEEN 1 AND 5),
    financing REAL NOT NULL DEFAULT 0
        CHECK (financing >= 0),
    name TEXT NOT NULL UNIQUE
        CHECK (length(name) BETWEEN 1 AND 100 AND trim(name) <> '')
)
""")

# diseases
cursor.execute("""
CREATE TABLE IF NOT EXISTS diseases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
        CHECK (length(name) BETWEEN 1 AND 100 AND trim(name) <> ''),
    severity INTEGER NOT NULL DEFAULT 1
        CHECK (severity >= 1)
)
""")

#  doctors
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
        CHECK (trim(name) <> ''),
    surname TEXT NOT NULL
        CHECK (trim(surname) <> ''),
    phone TEXT
        CHECK (phone IS NULL OR length(phone) = 10),
    salary REAL NOT NULL
        CHECK (salary > 0)
)
""")

#examinations
cursor.execute("""
CREATE TABLE IF NOT EXISTS examinations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
        CHECK (length(name) BETWEEN 1 AND 100 AND trim(name) <> ''),
    day_of_week INTEGER NOT NULL
        CHECK (day_of_week BETWEEN 1 AND 7),
    start_time TEXT NOT NULL
        CHECK (
            (
                start_time GLOB '[01][0-9]:[0-5][0-9]'
                OR start_time GLOB '2[0-3]:[0-5][0-9]'
            )
            AND start_time BETWEEN '08:00' AND '18:00'
        ),
    end_time TEXT NOT NULL
        CHECK (
            (
                end_time GLOB '[01][0-9]:[0-5][0-9]'
                OR end_time GLOB '2[0-3]:[0-5][0-9]'
            )
            AND end_time > start_time
        )
)
""")

#  wards
cursor.execute("""
CREATE TABLE IF NOT EXISTS wards (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    building INTEGER NOT NULL
        CHECK (building BETWEEN 1 AND 5),
    floor INTEGER NOT NULL
        CHECK (floor >= 1),
    name TEXT NOT NULL UNIQUE
        CHECK (length(name) BETWEEN 1 AND 20 AND trim(name) <> '')
)
""")

connection.commit()


#  дані у departments
departments = [
    (1, 50000, "Кардіологічне відділення"),
    (2, 35000, "Неврологічне відділення"),
    (3, 42000, "Хірургічне відділення")
]

cursor.executemany("""
    INSERT INTO departments (building, financing, name)
    VALUES (?, ?, ?)
""", departments)


# дані у diseases
diseases = [
    ("Гіпертонія", 2),
    ("Цукровий діабет", 3),
    ("Бронхіт", 1)
]

cursor.executemany("""
    INSERT INTO diseases (name, severity)
    VALUES (?, ?)
""", diseases)


# дані у doctors
doctors = [
    ("Олена", "Коваленко", "0501234567", 25000),
    ("Андрій", "Мельник", "0671234567", 30000),
    ("Ірина", "Шевченко", None, 28000)
]

cursor.executemany("""
    INSERT INTO doctors (name, surname, phone, salary)
    VALUES (?, ?, ?, ?)
""", doctors)


# дані  у examinations
examinations = [
    ("УЗД серця", 1, "09:00", "10:00"),
    ("МРТ головного мозку", 3, "10:30", "12:00"),
    ("Рентген грудної клітки", 5, "14:00", "15:00")
]

cursor.executemany("""
    INSERT INTO examinations (name, day_of_week, start_time, end_time)
    VALUES (?, ?, ?, ?)
""", examinations)


# 11.дані  у wards
wards = [
    (1, 2, "Палата 101"),
    (2, 3, "Палата 202"),
    (3, 1, "Палата 301")
]

cursor.executemany("""
    INSERT INTO wards (building, floor, name)
    VALUES (?, ?, ?)
""", wards)

connection.commit()


#  Функція перевірки обмежень
def test_error(description, sql, values):
    print(f"\nПеревірка: {description}")

    try:
        cursor.execute(sql, values)
        connection.commit()
        print("Помилки немає!")

    except sqlite3.IntegrityError as error:
        print("SQLite помилка:", error)
        connection.rollback()


# ==========================================
#  ПЕРЕВІРКА DEPARTMENTS
# ==========================================

# CHECK: корпус не може бути 6
# Очікувана помилка: CHECK constraint failed
test_error(
    "Корпус 6",
    "INSERT INTO departments (building, name) VALUES (?, ?)",
    (6, "Тестове відділення")
)

# CHECK: фінансування не може бути від'ємним
# Очікувана помилка: CHECK constraint failed
test_error(
    "Від'ємне фінансування",
    "INSERT INTO departments (building, financing, name) VALUES (?, ?, ?)",
    (1, -100, "Тестове відділення")
)

# CHECK: назва не може бути порожньою
# Очікувана помилка: CHECK constraint failed
test_error(
    "Порожня назва відділення",
    "INSERT INTO departments (building, name) VALUES (?, ?)",
    (1, "")
)

# UNIQUE: назва не може повторюватися
# Очікувана помилка: UNIQUE constraint failed
test_error(
    "Повторна назва відділення",
    "INSERT INTO departments (building, name) VALUES (?, ?)",
    (1, "Кардіологічне відділення")
)

# NOT NULL: корпус обов'язковий
# Очікувана помилка: NOT NULL constraint failed
test_error(
    "Корпус NULL",
    "INSERT INTO departments (building, name) VALUES (?, ?)",
    (None, "Тестове відділення")
)


# ==========================================
# ПЕРЕВІРКА DISEASES
# ==========================================

# CHECK: назва не може бути порожньою
# Очікувана помилка: CHECK constraint failed
test_error(
    "Порожня назва захворювання",
    "INSERT INTO diseases (name) VALUES (?)",
    ("",)
)

# CHECK: тяжкість не може бути меншою за 1
# Очікувана помилка: CHECK constraint failed
test_error(
    "Тяжкість 0",
    "INSERT INTO diseases (name, severity) VALUES (?, ?)",
    ("Тестова хвороба", 0)
)

# UNIQUE: назва захворювання унікальна
# Очікувана помилка: UNIQUE constraint failed
test_error(
    "Повторна назва захворювання",
    "INSERT INTO diseases (name) VALUES (?)",
    ("Гіпертонія",)
)


# ==========================================
#  ПЕРЕВІРКА DOCTORS
# ==========================================

# CHECK: ім'я не може бути порожнім
# Очікувана помилка: CHECK constraint failed
test_error(
    "Порожнє ім'я лікаря",
    "INSERT INTO doctors (name, surname, salary) VALUES (?, ?, ?)",
    ("", "Тест", 20000)
)

# CHECK: прізвище не може бути порожнім
# Очікувана помилка: CHECK constraint failed
test_error(
    "Порожнє прізвище лікаря",
    "INSERT INTO doctors (name, surname, salary) VALUES (?, ?, ?)",
    ("Тест", "", 20000)
)

# CHECK: телефон повинен містити рівно 10 символів
# Очікувана помилка: CHECK constraint failed
test_error(
    "Телефон із 9 символів",
    "INSERT INTO doctors (name, surname, phone, salary) VALUES (?, ?, ?, ?)",
    ("Тест", "Лікар", "123456789", 20000)
)

# CHECK: ставка повинна бути більшою за 0
# Очікувана помилка: CHECK constraint failed
test_error(
    "Ставка 0",
    "INSERT INTO doctors (name, surname, salary) VALUES (?, ?, ?)",
    ("Тест", "Лікар", 0)
)

# NOT NULL: ставка обов'язкова
# Очікувана помилка: NOT NULL constraint failed
test_error(
    "Ставка NULL",
    "INSERT INTO doctors (name, surname, salary) VALUES (?, ?, ?)",
    ("Тест", "Лікар", None)
)


# ==========================================
# ПЕРЕВІРКА EXAMINATIONS
# ==========================================

# CHECK: день тижня від 1 до 7
# Очікувана помилка: CHECK constraint failed
test_error(
    "День тижня 8",
    """INSERT INTO examinations
       (name, day_of_week, start_time, end_time)
       VALUES (?, ?, ?, ?)""",
    ("Тестове обстеження", 8, "09:00", "10:00")
)

# CHECK: час початку не може бути раніше 08:00
# Очікувана помилка: CHECK constraint failed
test_error(
    "Початок о 07:30",
    """INSERT INTO examinations
       (name, day_of_week, start_time, end_time)
       VALUES (?, ?, ?, ?)""",
    ("Тестове обстеження", 1, "07:30", "09:00")
)

# CHECK: час початку не може бути пізніше 18:00
# Очікувана помилка: CHECK constraint failed
test_error(
    "Початок о 18:30",
    """INSERT INTO examinations
       (name, day_of_week, start_time, end_time)
       VALUES (?, ?, ?, ?)""",
    ("Тестове обстеження", 1, "18:30", "19:00")
)

# CHECK: час завершення повинен бути більшим за початок
# Очікувана помилка: CHECK constraint failed
test_error(
    "Завершення раніше початку",
    """INSERT INTO examinations
       (name, day_of_week, start_time, end_time)
       VALUES (?, ?, ?, ?)""",
    ("Тестове обстеження", 1, "10:00", "09:00")
)

# CHECK: час завершення не може дорівнювати часу початку
# Очікувана помилка: CHECK constraint failed
test_error(
    "Однаковий час початку і завершення",
    """INSERT INTO examinations
       (name, day_of_week, start_time, end_time)
       VALUES (?, ?, ?, ?)""",
    ("Тестове обстеження", 1, "10:00", "10:00")
)

# UNIQUE: назва обстеження унікальна
# Очікувана помилка: UNIQUE constraint failed
test_error(
    "Повторна назва обстеження",
    """INSERT INTO examinations
       (name, day_of_week, start_time, end_time)
       VALUES (?, ?, ?, ?)""",
    ("УЗД серця", 2, "09:00", "10:00")
)


# ==========================================
# ПЕРЕВІРКА WARDS
# ==========================================

# CHECK: корпус від 1 до 5
# Очікувана помилка: CHECK constraint failed
test_error(
    "Корпус палати 6",
    "INSERT INTO wards (building, floor, name) VALUES (?, ?, ?)",
    (6, 2, "Палата 401")
)

# CHECK: поверх не може бути меншим за 1
# Очікувана помилка: CHECK constraint failed
test_error(
    "Поверх 0",
    "INSERT INTO wards (building, floor, name) VALUES (?, ?, ?)",
    (1, 0, "Палата 401")
)

# CHECK: назва палати не може бути порожньою
# Очікувана помилка: CHECK constraint failed
test_error(
    "Порожня назва палати",
    "INSERT INTO wards (building, floor, name) VALUES (?, ?, ?)",
    (1, 2, "")
)

# UNIQUE: назва палати не може повторюватися
# Очікувана помилка: UNIQUE constraint failed
test_error(
    "Повторна назва палати",
    "INSERT INTO wards (building, floor, name) VALUES (?, ?, ?)",
    (1, 2, "Палата 101")
)


# ==========================================
# ПЕРЕВІРКА РЕЗУЛЬТАТІВ
# ==========================================

print("\n========== КІЛЬКІСТЬ ЗАПИСІВ ==========")

tables = [
    "departments",
    "diseases",
    "doctors",
    "examinations",
    "wards"
]

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    print(f"{table}: {cursor.fetchone()[0]}")


print("\n========== DEPARTMENTS ==========")
cursor.execute("SELECT * FROM departments")
for row in cursor.fetchall():
    print(row)

print("\n========== DISEASES ==========")
cursor.execute("SELECT * FROM diseases")
for row in cursor.fetchall():
    print(row)

print("\n========== DOCTORS ==========")
cursor.execute("SELECT * FROM doctors")
for row in cursor.fetchall():
    print(row)

print("\n========== EXAMINATIONS ==========")
cursor.execute("SELECT * FROM examinations")
for row in cursor.fetchall():
    print(row)

print("\n========== WARDS ==========")
cursor.execute("SELECT * FROM wards")
for row in cursor.fetchall():
    print(row)


connection.close()

print("\nРоботу з базою hospital.db завершено!")
