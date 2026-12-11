import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET , socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))

    print("Ви підключилися до кав'ярні!")
    print("Команди: MENU, ORDER, BILL, EXIT")

    while True:
        message = input("Ви: ").strip()

        if not message:
            continue

        client.sendall(message.encode("utf-8")) # Надсилаю команду серверу

        data = client.recv(1024)# Отримую відповідь сервера

        if not data:
            print("Сервер закрив з'єднання")
            break

        answer = data.decode("utf-8")
        print(f"Сервер: {answer}") 

        parts = message.split() 

        if parts and parts[0].upper() == "EXIT":
            break 