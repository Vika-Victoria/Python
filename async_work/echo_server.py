import socket

HOST = '127.0.0.1'
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Server started at {HOST}:{PORT}. Waiting for clients...")

    conn, addr = server.accept()
    with conn:
        print(f"Client connected at {addr[0]}:{addr[1]}")
        while True:
            data = conn.recv(1024)
            if not data:
                break
            print(f"Received {data.decode()}")
            conn.sendall(data)

    print(f"Client disconnected at {addr[0]}:{addr[1]}")
 