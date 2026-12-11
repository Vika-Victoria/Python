import socket

HOST = '127.0.0.1'
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    print(f"Connected to {HOST}:{PORT}")

    while True:
        message = input("> ")

        if not message:
            break
        client.sendall(message.encode('utf-8'))
        data = client.recv(1024)
        print(f"Received {data.decode('utf-8')}")

 