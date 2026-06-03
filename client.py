import socket

target_ip = "127.0.0.1"
target_port = 9999

for i in range(20):

    client = socket.socket()

    client.connect((target_ip, target_port))

    client.send(
        f"Connection Attempt {i}".encode()
    )

    client.close()