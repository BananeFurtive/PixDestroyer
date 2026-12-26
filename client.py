import json
import socket
import threading

from config import SERVER_IP, PORT


lock = threading.Lock()
sock = None


def connect():
    global sock
    if sock is None:
        sock = socket.socket()
        sock.connect((SERVER_IP, PORT))
    return sock


def send(name, value):
    data = json.dumps({name: value}).encode()
    with lock:
        connect().sendall(len(data).to_bytes(4, "big") + data)


def recv_exact(connection, size):
    data = b""
    while len(data) < size:
        chunk = connection.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Connexion au serveur perdue")
        data += chunk
    return data


def wait():
    with lock:
        connection = connect()
        header = recv_exact(connection, 4)
        size = int.from_bytes(header, "big")
        data = recv_exact(connection, size)
        return json.loads(data)
