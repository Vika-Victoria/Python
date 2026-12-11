
import socket
import threading

HOST = '127.0.0.1'
PORT = 5000


def handle_client_thread(conn, addr):
    thread_name = threading.current_thread().name
    print(f"{thread_name} connected {addr}")
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            conn.sendall(data)
    print(f"{thread_name} client {addr} disconnected")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Multithreading server Listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=handle_client_thread, args=(conn, addr),daemon=True)
            thread.start()
            print(f"Active client: {threading.active_count() - 1}")


if __name__ == "__main__":
    main()


HOST = '127.0.0.1'
PORT = 5000


def handle_client_thread(conn, addr):
    thread_name = threading.current_thread().name
    print(f"{thread_name} connected {addr}")
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            conn.sendall(data)
    print(f"{thread_name} client {addr} disconnected")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Multithreading server Listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=handle_client_thread, args=(conn, addr),daemon=True)
            thread.start()
            print(f"Active client: {threading.active_count() - 1}")


if __name__ == "__main__":
    main()

     