import socket
import threading

clients = []
lock = threading.Lock()

def handle(conn):
    buffer = b""

    while True:
        try:
            data = conn.recv(4096)
            if not data:
                break

            buffer += data

            while len(buffer) >= 4:
                size = int.from_bytes(buffer[:4], "big")

                if len(buffer) < size + 4:
                    break

                message = buffer[4:size + 4]
                buffer = buffer[size + 4:]

                with lock:
                    for client in clients[:]:
                        try:
                            client.sendall(len(message).to_bytes(4, "big") + message)
                        except:
                            clients.remove(client)

        except:
            break

    with lock:
        if conn in clients:
            clients.remove(conn)
    conn.close()

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 5000))
server.listen()

while True:
    conn, _ = server.accept()

    with lock:
        clients.append(conn)

    threading.Thread(target=handle, args=(conn,), daemon=True).start()