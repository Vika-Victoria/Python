import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

MENU = {
    "еспресо": 45,
    "капучино": 65,
    "лате": 70,
    "круасан": 55,
}


def format_menu():
    items = []

    for name, price in MENU.items():
        items.append(f"{name} — {price} грн")

    return "; ".join(items)


def add_to_order(order, parts):
    # перевіряємо кількість слів
    if len(parts) != 3:
        return "Формат: ORDER <позиція> <кількість>"

    name = parts[1].lower()

    # перевіряємо, чи є позиція в меню
    if name not in MENU:
        return f"Позиції '{name}' немає в меню"

    try:
        quantity = int(parts[2])
    except ValueError:
        return "Кількість має бути додатним цілим числом"

    if quantity <= 0:
        return "Кількість має бути додатним цілим числом"

    # + кількість до вже замовленої
    order[name] = order.get(name, 0) + quantity

    return f"Додано: {name} x{quantity}"


def format_bill(order):
    if not order:
        return "Замовлення порожнє"

    items = []
    total = 0

    for name, quantity in order.items():
        price = MENU[name] * quantity
        total += price

        items.append(f"{name} x{quantity} = {price} грн")

    return " | ".join(items) + f" | Разом: {total} грн"

# обробляє команди одного клієнтаe
def handle_client(conn, addr):
    order = {}

    print(f"Підключився клієнт: {addr}")

    with conn:
        while True:
            data = conn.recv(1024)

            if not data:
                break

            message = data.decode("utf-8")
            parts = message.split()

            if not parts:
                continue

            command = parts[0].upper()

            if command == "MENU":
                answer = format_menu()
            elif command == "ORDER":
                answer = add_to_order(order, parts)
            elif command == "BILL":
                answer = format_bill(order)
            elif command == "EXIT":
                answer = "Дякуємо! До побачення"
                conn.sendall(answer.encode("utf-8"))
                break
            else:
                answer = f"Невідома команда: {parts[0]}"

            conn.sendall(answer.encode("utf-8"))

    print(f"Клієнт відключився: {addr}")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        server.bind((HOST, PORT))
        server.listen()

        print(f"Кав'ярня працює на {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(conn, addr),
                daemon=True,
            )

            thread.start()


if __name__ == "__main__":
    main()