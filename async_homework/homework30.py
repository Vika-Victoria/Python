# Завдання 1. Два паралельні лічильники 

# Створіть дві функції:перша виводить числа від 1 до 10;друга виводить числа від 10 до 1.
# Запустіть кожну функцію в окремому потоці.
# Між виведенням чисел зробіть невелику затримку:time.sleep(0.5)
# Програма повинна дочекатися завершення обох потоків. Обов'язково використати: Thread, start(), join().

import threading
import time

def count_up():
    for number in range(1, 11):
        print(f"Перший потік: {number}")
        time.sleep(0.5)

def count_down():
    for number in range(10, 0, -1):
        print(f"Другий потік: {number}")  
        time.sleep(0.5)

thread1 = threading.Thread(target=count_up)  
thread2 = threading.Thread(target=count_down) 

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Обидва потоки завершили роботу!")


# Завдання 2. Завантаження файлів 

# Уявіть, що програма одночасно завантажує три файли:photo.jpg video.mp4 document.pdf
# Для кожного файлу створіть окремий потік.
# Функція повинна отримувати назву файлу та виводити:
# Початок завантаження photo.jpg
# ...
# photo.jpg завантажено

# Для імітації завантаження використайте:time.sleep()
# Для різних файлів встановіть різний час завантаження.
# Наприкінці, після завершення всіх потоків, програма повинна вивести:Усі файли завантажено!

import threading
import time

def download_file(filename, duration):
    print(f"Початок завантаження {filename}")

    time.sleep(duration)

    print(f"{filename} завантажено")


thread1 = threading.Thread(target=download_file, args=("photo.jpg", 2))
thread2 = threading.Thread(target=download_file, args=("video.mp4", 4))   
thread3 = threading.Thread(target=download_file, args=("document.pdf", 3)) 

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print("Усі файли завантажено!")


# Завдання 3. Гонка спортсменів

# Створіть функцію:def runner(name): ...
# Кожен спортсмен повинен пройти 5 етапів.
# Наприклад:
# Олег пройшов етап 1
# Анна пройшла етап 1
# Олег пройшов етап 2
# Максим пройшов етап 1
# ...
# Анна фінішувала!
# Створіть 3 потоки для трьох спортсменів.Час проходження кожного етапу повинен бути випадковим: random.uniform(0.5, 1.5)
# Подумайте, чому спортсмени фінішують у різному порядку.

import threading
import time
import random

def runner(name):
    # Кожен спортсмен проходить 5 етапів
    for stage in range(1, 6):
        duration = random.uniform(0.5, 1.5) # Випадкова затримка від 0.5 до 1.5 секунди

        time.sleep(duration)

        print(f"{name} пройшов етап {stage}")

    print(f"{name} фінішував!")    


thread1 = threading.Thread(target=runner, args=("Олег",))
thread2 = threading.Thread(target=runner, args=("Анна",))
thread3 = threading.Thread(target=runner, args=("Максим",))

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print("Змагання завершено!")


# Завдання 4. Паралельні обчислення ⭐⭐⭐
# Користувач задає два діапазони чисел.
# Наприклад:1–100 101–200
# Створіть два потоки:перший знаходить суму чисел першого діапазону; другий — суму чисел другого діапазону.
# Кожен потік повинен вивести свій результат.
# Основна програма повинна дочекатися завершення обох потоків і тільки після цього написати: Обчислення завершено.

import threading

def calculate_sum(start, end):
    total = 0 

    for number in range(start, end + 1):
        total += number

    print(f"Сума чисел від {start} до {end}: {total}")


start1 = int(input("Введіть початок першого діапазону: "))
end1 = int(input("Введіть кінець першого діапазону: "))

start2 = int(input("Введіть початок другого діапазону: "))
end2 = int(input("Введіть кінець другого діапазону: "))

thread1 = threading.Thread(target=calculate_sum, args=(start1, end1))
thread2 = threading.Thread(target=calculate_sum, args=(start2, end2))

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Обчислення завершено.")


# Завдання 5. Кафе — приготування замовлень 
# У кафе надійшли замовлення:
# orders = [
#     ("Pizza", 4),
#     ("Coffee", 2),
#     ("Burger", 3),
#     ("Pasta", 5)
# ]

# Друге значення — час приготування в секундах.Кожне замовлення повинно готуватися в окремому потоці.
# Наприклад:
# Починаємо готувати Pizza
# Починаємо готувати Coffee
# Починаємо готувати Burger
# Починаємо готувати Pasta

# Coffee готово!
# Burger готово!
# Pizza готово!
# Pasta готово!

# Усі замовлення готові!

# Не можна просто послідовно викликати функцію приготування — потрібно створити потоки.

import threading
import time

orders = [
    ("Pizza", 4),
    ("Coffee", 2),
    ("Burger", 3),
    ("Pasta", 5)
]

def prepare_order(name, duration):
    print(f"Починаємо готувати {name}")

    time.sleep(duration)

    print(f"{name} готово!")

threads = []

# Створюємо окремий потік для кожного замовлення
for order in orders:
    name = order[0]
    duration = order[1]

    thread = threading.Thread(target=prepare_order, args=(name, duration))
    threads.append(thread)# Зберігаємо потік у списку

for thread in threads:
    thread.start()    

for thread in threads:
    thread.join()

print("Усі замовлення готові!")


# Завдання 6. Мініпроєкт «Служба доставки» 

# Є декілька кур'єрів: Courier 1 Courier 2 Courier 3
# Кожен кур'єр отримує окреме замовлення і проходить три етапи:
# Courier 1: отримав замовлення
# Courier 1: забрав замовлення
# Courier 1: їде до клієнта
# Courier 1: замовлення доставлено

# Кожен етап займає випадковий час.
# Кожен кур'єр працює в окремому потоці, тому повідомлення різних кур'єрів повинні перемішуватися.
# Після завершення всіх потоків:=== УСІ ЗАМОВЛЕННЯ ДОСТАВЛЕНО ===
# Додаткове завдання: порахуйте час виконання всієї програми за допомогою:time.time()
# Після цього запустіть ті самі доставки без потоків і порівняйте час.
# Остання частина тут особливо корисна: вони не просто використають Thread, а на практиці побачать, навіщо потрібна багатопотоковість для задач з очікуванням.


import threading
import time
import random

deliveries = []

for number in range(1 , 4):
    courier = f"Courier {number}"

    duration = (
        random.uniform(0.5, 1.5),
        random.uniform(0.5, 1.5),
        random.uniform(0.5, 1.5)
    )

    deliveries.append((courier, duration))


def delivery(courier, durations):
    print(f"{courier}: отримав замовлення")
    time.sleep(durations[0])

    print(f"{courier}: забрав замовлення")
    time.sleep(durations[1])

    print(f"{courier}: їде до клієнта")
    time.sleep(durations[2])

    print(f"{courier}: замовлення доставлено")

def run_with_threads():
    thread = [] 

    # окремий потік для кожного кур'єра
    for courier, durations in deliveries:
        thread = threading.Thread(
            target=delivery,
            args=(courier, durations)
        )

        threads.append(thread)


    for thread in threads:
        thread.start() 

    for thread in threads:
        thread.join()  

    print("=== УСІ ЗАМОВЛЕННЯ ДОСТАВЛЕНО ===")        
 
def run_without_threads():#  ф-я послідовного виконання доставок 
    for courier, duration in deliveries:
        delivery(courier, duration)

    print("=== УСІ ЗАМОВЛЕННЯ ДОСТАВЛЕНО ===")


# 1. Запуск із багатопоточністю
print("\n=== ДОСТАВКА З ПОТОКАМИ ===")

start_time = time.time()

run_with_threads()

end_time = time.time()

thread_time = end_time - start_time

print(f"Час виконання з потоками: {thread_time:.2f} сек.")

# 2. Запуск без багатопоточності

print("\n=== ДОСТАВКА БЕЗ ПОТОКІВ ===")

start_time = time.time()

run_without_threads()

end_time = time.time()

sequential_time = end_time - start_time

print(f"Час виконання без потоків: {sequential_time:.2f} сек.")

# 3. Порівняння результатів

print("\n=== ПОРІВНЯННЯ ЧАСУ ===")

print(f"З потоками:    {thread_time:.2f} сек.")
print(f"Без потоків:   {sequential_time:.2f} сек.")

print(f"Різниця:       {sequential_time - thread_time:.2f} сек.")

