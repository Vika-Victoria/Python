# # print('hello 1')
# # print("hello 2")

# import threading
# import time

# # print(threading.current_thread())
# # print(threading.main_thread().name)


# def work():
#     print("start")
#     time.sleep(3)
#     print("2 threed working")

# thread1 = threading.Thread(target=work)
# thread1.start()
# thread1.join()

# print("end")

# def download(filename):
#     print("start", filename)
#     time.sleep(3)
#     print("finash", filename)

# start = time.perf_counter()
# t1 = threading.Thread(target=download, args=("photo1.png", ))    
# t2 = threading.Thread(target=download, args=("photo2.png", ))
# t3 = threading.Thread(target=download, args=("photo3.png", ))     

# t1.start()
# t2.start()
# t3.start()

# t1.join()
# t2.join()
# t3.join()

# end = time.perf_counter()

# print(f"time: {end-start}")
# print("all files download")

# start = time.perf_counter()
# download("photo1.png")
# download("photo2.png")
# download("photo3.png")
# end = time.perf_counter()
# print(f"time: {end-start}")


# Завдання 1Користувач вводить з клавіатури значення у список. Після чого запускаються два потоки. 
# Перший потік знаходить максимум у списку. Другий потік знаходить мінімум у списку. Результати обчислень виведіть на екран. 

# import threading

# def find_max(numbers):
    # maximum = max(numbers)
    # print(f"Максимальне значення: {maximum}")

# def find_min(numbers):
    # minimum = min(numbers)
    # print(f"Мінімальне значення: {minimum}")

# numbers = []

# count = int(input("Скільки чисел бажаєте ввести? "))

# for i in range(count):
#     number = int(input(f"Введіть число {i + 1}: "))
#     numbers.append(number)

# thread1 = threading.Thread(target=find_max, args=(numbers,))
# thread2 = threading.Thread(target=find_min, args=(numbers,))

# thread1.start()
# thread2.start()

# thread1.join()
# thread2.join()

# print("Усі потоки завершили роботу")


# Завдання 2Користувач вводить з клавіатури шлях до файлу, що містить набір чисел.
# Після чого запускаються два потоки. Перший потік створює новий файл, в який запише лише парні елементи списку. 
# Другий потік створює новий файл, в який запише лише непарні елементи списку.
# Кількість парних і непарних елементів виводиться на екран.


# import threading

# def write_even(numbers):
#     even_numbers = []
#     for number in numbers:
#         if number % 2 == 0:
#             even_numbers.append(number)

#     with open("even.txt", "w") as file:
#         for number in even_numbers:
#             file.write(str(number) + "\n")

#     print(f"Кількість парних чисел: {len(even_numbers)}")

# def write_odd(numbers):
#     odd_numbers = []
#     for number in numbers:
#         if number % 2 != 0:
#             odd_numbers.append(number)

#     with open("odd.txt", "w") as file:
#         for number in odd_numbers:
#             file.write(str(number) + "\n")

#     print(f"Кількість непарних чисел: {len(odd_numbers)}")

# file_path = input("Введіть шлях до файлу: ")
# numbers = []

# try:
#     with open(file_path, "r") as file:

#         for line in file:
#             numbers.append(int(line.strip()))

# except FileNotFoundError:
#     print("Файл не знайдено")

# except ValueError:
#     print("Файл повинен містити лише цілі числа")

# else:
#     thread1 = threading.Thread(target=write_even, args=(numbers,))
#     thread2 = threading.Thread(target=write_odd, args=(numbers,))

#     thread1.start()
#     thread2.start()

#     thread1.join()
#     thread2.join()

#     print("\nОбробку файлу завершено")
#     print("Результати записані у файли even.txt та odd.txt")


import threading
import time

# lock = threading.Lock()

# with lock:
#     pass

# balance = 1000

# def withdraw(name, amount):
#     global balance
#     with lock:
#         print(name, " check balance")
#         if balance >= amount:
#             time.sleep(1)
#             balance -= amount
#             print(name, " get", amount)
#         else:
#             print(name, " not enought money")

# t1 = threading.Thread(target=withdraw, args=("max",400))   
# t2 = threading.Thread(target=withdraw, args=("den",800))   

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print(balance)

# from queue import Queue
# tasks = Queue()

# tasks.put("photo1.jpg")
# tasks.put("photo2.jpg")
# tasks.put("photo3.jpg")

# # tasks.get()
# # tasks.task_done()

# # tasks.join()

# def worker():
#     while True:
#         task = tasks.get()
#         print(threading.current_thread().name, " get ", task)
#         time.sleep(2)
#         tasks.task_done()

# for i in range(3):
#     thread = threading.Thread(target=worker)
#     thread.start()   

# from multiprocessing import Process
# import os

# def work():
#     print('process id: ', os.getpgid())

# def worker(queue:{put} ):
#     queue.put("hello")    

# if __name__ == '__main__':
    # p1 = Process(target=work)
    # p2 = Process(target=work)
    # p1.start()
    # p2.start()
    # p1.join()
    # p2.join()

    # queue = Queue()
    # process = Process(target=worker, args=(queue,))
    # process.start()

    # message = queue.get()
    # print(message)
    # process.join()


# Завдання 3
# Користувач вводить з клавіатури шлях до файлу та слово для пошуку. Після чого запускається потік для пошуку цього слова у файлі. 
# Результат пошуку виведіть на екран.

import threading

def search_word(file_path, word):

    try:
        with open(file_path, "r", encoding="utf-8") as file:

            text = file.read()

            # шукаємо слово без урахування великих і малих літер
            count = text.lower().count(word.lower())

            if count > 0:
                print(f"Слово '{word}' знайдено!")
                print(f"Кількість входжень: {count}")
            else:
                print(f"Слово '{word}' не знайдено")

    except FileNotFoundError:
        print("Файл не знайдено")


file_path = input("Введіть шлях до файлу: ")

word = input("Введіть слово для пошуку: ")

thread = threading.Thread(
    target=search_word,
    args=(file_path, word)
)

thread.start()

thread.join()

print("Пошук завершено")



