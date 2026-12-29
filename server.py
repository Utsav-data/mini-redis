import socket
import threading

PORT = 6379
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)   #address = ip address + port number
FORMAT = "utf-8"
store = {}
lock = threading.Lock()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#AF_INET = IPv4(ip address type)
#SOCK_STREAM = TCP(Protocol)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
#avoids port already in use error when restarting the server

server.bind(ADDR)       #bind the socket to the address

def send_message(conn, msg):
    conn.sendall(msg.encode(FORMAT))

def handle_command(msg):
    parts = msg.split()
    if not parts:
        return "Error: Empty command"
    cmd = parts[0].upper()
    with lock:
        if cmd == "PING":
            return "+PONG"
        elif cmd == "SET":
            if len(parts)!=3:
                return "Error: SET command requires key and value"
            key, value = parts[1], parts[2]
            store[key] = value
            return "+OK"
        elif cmd == "GET":
            if len(parts)!=2:
                return "Error: GET command requires key"
            key = parts[1]
            return store.get(key, "(nil)")
        elif cmd == "DEL":
            if len(parts)!=2:
                return "Error: DEL command requires key"
            key = parts[1]
            if key in store:
                del store[key]
                return "+OK"
            else:
                return 0
        elif cmd == "EXISTS":
            if len(parts)!=2:
                return "Error: EXISTS command requires key"
            key = parts[1]
            return 1 if key in store else 0
        else:
            return f"Error: Unknown command '{cmd}'"

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    while True:
        try:
            msg = conn.recv(1024).decode(FORMAT).strip()
            if not msg or msg == "DISCONNECT":
                break
            print(f"[{addr}] {msg}")
            reply = handle_command(msg)
            send_message(conn, reply)
        except ConnectionResetError:
            break
    print(f"[DISCONNECTED] {addr}")
    conn.close()

def listen():
    server.listen()
    print(f"[LISTENING] Server is listening on {SERVER}:{PORT}")
    while True:
        conn, addr = server.accept()    #accept incoming connection
                                        #addr = (ip_address + port) of client
                                        #conn = socket object for client
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

listen()
