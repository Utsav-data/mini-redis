import socket
import threading

PORT = 6379
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
FORMAT = "utf-8"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def receive_messages():
    while True:
        try:
            msg = client.recv(1024).decode(FORMAT)
            if not msg:  # Server band ho gaya
                print("\n[SERVER CLOSED]")
                break
            print(f"\n[SERVER] {msg}")
        except OSError:
            break

def send_message(msg):
    client.sendall(msg.encode(FORMAT))

# daemon=True taaki client band hote hi background thread bhi band ho jaye
threading.Thread(target=receive_messages, daemon=True).start()

while True:
    user_msg = input("You: ")
    send_message(user_msg)
    if user_msg == "DISCONNECT":
        break

client.close()