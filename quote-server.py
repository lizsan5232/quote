import random
import socket

QUOTES = ["PIE", "HELLO", "TEN PIES"]
SERVER_NAME = "FIREFLY"
PORT = 23176

S = socket.socket() #an instance of a socket class

S.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
S.bind(("0.0.0.0", PORT)) #Ask the OS to create a socket an this computer
S.listen()
print(f"Server started on port {PORT}")

while True: #We'll kill our app with CTRL+C
    conn, addr = S.accept()
    quote = random.choice(QUOTES)
    print(f"Sending a random message to {addr[0]}: {quote}")
    conn.send(quote.encode())
    conn.close()

