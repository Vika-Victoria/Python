# Завдання 2. SELECT-запити
# У файлі queries.py виконайте запити до grades.db . Результат кожного виведіть циклом for з
# підписом, що це за запит. Значення від користувача передавайте тільки через ? .
# 1. Виведіть ПІБ і назву групи всіх студентів.
# 2. Знайдіть студентів із середньою оцінкою вище 10.
# 3. Знайдіть студентів з міста, яке вводить користувач.
# 4. Знайдіть студентів з України із середньою оцінкою 9 і вище.
# 5. Виведіть студентів із середньою оцінкою від 6 до 9, від більшої до меншої.
# 6. Виведіть трьох студентів з найвищою середньою оцінкою.
# 7. Знайдіть студентів двох груп (наприклад, PY-41 і WEB-11) через IN .
# 8. Знайдіть студентів з поштою на gmail.com.
# 9. Знайдіть студентів, народжених після 2005 року, відсортованих за датою народження.
# 10. Користувач вводить назву предмета — виведіть студентів, у яких це предмет з мінімальною
# середньою оцінкою.
# Бонус: знайдіть студентів без телефону. Підказка — нижче



import sqlite3

connection = sqlite3.connect("grades.db")
cursor = connection.cursor()


# 1. ПІБ і назва групи всіх студентів
print("\n1. ПІБ і група всіх студентів:")

cursor.execute("""
    SELECT full_name, group_name
    FROM student_grades
""")

for student in cursor.fetchall():
    print(student)


# 2. Студенти із середньою оцінкою вище 10
print("\n2. Студенти із середньою оцінкою вище 10:")

cursor.execute("""
    SELECT full_name, avg_grade
    FROM student_grades
    WHERE avg_grade > ?
""", (10,))

for student in cursor.fetchall():
    print(student)


# 3. Студенти з міста, яке вводить користувач
print("\n3. Пошук студентів за містом:")

city = input("Введіть назву міста: ")

cursor.execute("""
    SELECT full_name, city, group_name
    FROM student_grades
    WHERE city = ?
""", (city,))

for student in cursor.fetchall():
    print(student)


# 4. Студенти з України із середньою оцінкою 9 і вище
print("\n4. Студенти з України із середньою оцінкою від 9:")

cursor.execute("""
    SELECT full_name, country, avg_grade
    FROM student_grades
    WHERE country = ? AND avg_grade >= ?
""", ("Україна", 9))

for student in cursor.fetchall():
    print(student)


# 5. Студенти з оцінкою від 6 до 9,
# від більшої оцінки до меншої
print("\n5. Студенти з оцінкою від 6 до 9:")

cursor.execute("""
    SELECT full_name, avg_grade
    FROM student_grades
    WHERE avg_grade BETWEEN ? AND ?
    ORDER BY avg_grade DESC
""", (6, 9))

for student in cursor.fetchall():
    print(student)


# 6. Три студенти з найвищою середньою оцінкою
print("\n6. Три найкращі студенти:")

cursor.execute("""
    SELECT full_name, avg_grade
    FROM student_grades
    ORDER BY avg_grade DESC
    LIMIT ?
""", (3,))

for student in cursor.fetchall():
    print(student)


# 7. Студенти двох груп через IN
print("\n7. Студенти груп Python-101 і Python-102:")

cursor.execute("""
    SELECT full_name, group_name
    FROM student_grades
    WHERE group_name IN (?, ?)
""", ("Python-101", "Python-102"))

for student in cursor.fetchall():
    print(student)


# 8. Студенти з поштою на gmail.com
print("\n8. Студенти з Gmail:")

cursor.execute("""
    SELECT full_name, email
    FROM student_grades
    WHERE email LIKE ?
""", ("%@gmail.com",))

for student in cursor.fetchall():
    print(student)


# 9. Студенти, народжені після 2005 року
print("\n9. Студенти, народжені після 2005 року:")

cursor.execute("""
    SELECT full_name, birth_date
    FROM student_grades
    WHERE birth_date >= ?
    ORDER BY birth_date ASC
""", ("2006-01-01",))

for student in cursor.fetchall():
    print(student)


# 10. Студенти, у яких введений предмет має мінімальну середню оцінку
print("\n10. Пошук студентів за предметом з мінімальною оцінкою:")

subject = input("Введіть назву предмета: ")

cursor.execute("""
    SELECT full_name, min_subject, avg_grade
    FROM student_grades
    WHERE min_subject = ?
""", (subject,))

for student in cursor.fetchall():
    print(student)


# Студенти без телефону
print("\nБонус. Студенти без телефону:")

cursor.execute("""
    SELECT full_name, email
    FROM student_grades
    WHERE phone IS NULL
""")

for student in cursor.fetchall():
    print(student)


connection.close()

print("\nУсі запити виконано!")
