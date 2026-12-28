import socket
import threading

PORT = 6379
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
FORMAT = "utf-8"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(ADDR)

def send_message(conn, msg):
    conn.sendall(msg.encode(FORMAT))

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    while True:
        try:
            msg = conn.recv(1024).decode(FORMAT).strip()
            if not msg or msg == "DISCONNECT":
                break
            print(f"[{addr}] {msg}")
            reply = "+PONG" if msg.upper() == "PING" else f"Server received: {msg}"
            send_message(conn, reply)
        except ConnectionResetError:
            break
    print(f"[DISCONNECTED] {addr}")
    conn.close()

def listen():
    server.listen()
    print(f"[LISTENING] Server is listening on {SERVER}:{PORT}")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

listen()  # <-- Yeh line missing thi!