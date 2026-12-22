# Завдання 1. База оцінок студентів
# Напишіть програму grades.py , яка створює базу grades.db і в ній таблицю оцінок студентів
# student_grades . Потрібно зберігати таку інформацію:
# Що зберігаємо Назва стовпця
# ПІБ студента full_name
# Місто city
# Країна country
# Дата народження birth_date
# Електронна адреса email
# Контактний телефон phone
# Назва групи group_name
# Середня оцінка за рік з усіх предметів avg_grade
# Предмет з мінімальною середньою оцінкою min_subject
# Предмет з максимальною середньою оцінкою max_subject
# Типи даних і обмеження оберіть самі. Обов’язкові вимоги:
# стовпець id — PRIMARY KEY ;
# NOT NULL для полів, без яких запис не має сенсу; телефон може бути порожнім;
# електронна адреса — унікальна;
# середня оцінка — від 1 до 12 (через CHECK );
# дата народження — текстом у форматі 'РРРР-ММ-ДД' , наприклад '2006-03-14' ;
# додайте щонайменше 8 студентів через executemany : різні міста, групи, щонайменше одна
# країна не Україна і один студент без телефону.



import sqlite3

connection = sqlite3.connect("grades.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student_grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    city TEXT NOT NULL,
    country TEXT NOT NULL,
    birth_date TEXT NOT NULL
        CHECK (
            birth_date GLOB
            '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'
        ),
    email TEXT NOT NULL UNIQUE,
    phone TEXT,
    group_name TEXT NOT NULL,
    avg_grade REAL NOT NULL CHECK (avg_grade BETWEEN 1 AND 12),
    min_subject TEXT NOT NULL,
    max_subject TEXT NOT NULL
)
""")

students = [
    (
        "Анна Коваленко", "Київ", "Україна",
        "2005-03-14", "anna@example.com", "+380501112233",
        "Python-101", 10.5, "Фізика", "Математика"
    ),
    (
        "Олександр Петренко", "Львів", "Україна",
        "2006-07-22", "oleksandr@example.com", "+380671112233",
        "Python-101", 9.2, "Хімія", "Інформатика"
    ),
    (
        "Марія Шевченко", "Одеса", "Україна",
        "2005-11-09", "maria@example.com", "+380931112233",
        "Python-102", 11.3, "Історія", "Математика"
    ),
    (
        "Дмитро Бондар", "Харків", "Україна",
        "2006-01-18", "dmytro@example.com", "+380991112233",
        "Python-102", 8.7, "Фізика", "Англійська мова"
    ),
    (
        "Ірина Мельник", "Варшава", "Польща",
        "2005-05-30", "iryna@example.com", "+48500111222",
        "Python-103", 10.8, "Хімія", "Інформатика"
    ),
    (
        "Максим Ткаченко", "Дніпро", "Україна",
        "2006-09-12", "maksym@example.com", None,
        "Python-103", 7.5, "Біологія", "Математика"
    ),
    (
        "Софія Кравченко", "Полтава", "Україна",
        "2005-12-03", "sofia@example.com", "+380631112233",
        "Python-104", 11.7, "Фізика", "Інформатика"
    ),
    (
        "Артем Савченко", "Черкаси", "Україна",
        "2006-04-25", "artem@example.com", "+380681112233",
        "Python-104", 9.8, "Хімія", "Математика"
    )
]

cursor.executemany("""
    INSERT INTO student_grades (
        full_name,
        city,
        country,
        birth_date,
        email,
        phone,
        group_name,
        avg_grade,
        min_subject,
        max_subject
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", students)

connection.commit()

print("Студентів додано:", cursor.rowcount)

print("\nСписок студентів:")

cursor.execute("SELECT * FROM student_grades")

for student in cursor.fetchall():
    print(student)

connection.close()

print("\nРоботу з базою даних завершено.")
