
import socket
import threading

HOST = '0.0.0.0'
PORT = 5000

# Store connected clients
clients = {}
clients_lock = threading.Lock()


# Send a message to all connected clients
def broadcast(message, sender=None):
    with clients_lock:
        connected_clients = list(clients.items())

    for client, username in connected_clients:
        if client != sender:
            try:
                client.sendall(message.encode('utf-8'))
            except:
                remove_client(client)


# Remove a disconnected client
def remove_client(client):
    with clients_lock:
        username = clients.pop(client, None)

    try:
        client.close()
    except:
        pass

    if username:
        print(f"{username} left the chat!")
        broadcast(f"{username} left the chat!\n")


# Handle each client
def handle_client(client, address):
    username = None

    try:
        # Receive username
        username = client.recv(1024).decode('utf-8').strip()

        if not username:
            return

        # Check for duplicate usernames
        with clients_lock:
            if any(name.lower() == username.lower()
                   for name in clients.values()):
                client.sendall(b"ERROR: Username already taken!\n")
                return

            clients[client] = username

        print(f"{username} connected from {address}")

        broadcast(f"{username} joined the chat!\n")

        # Receive messages continuously
        while True:
            message = client.recv(1024)

            if not message:
                break

            message = message.decode('utf-8').strip()

            if not message:
                continue

            if message == "/quit":
                break

            # Online users command
            if message == "/users":
                with clients_lock:
                    users = ", ".join(clients.values())

                client.sendall(
                    f"Online Users: {users}\n".encode('utf-8')
                )
                continue

            # Private message command
            if message.startswith("/msg "):
                parts = message.split(" ", 2)

                if len(parts) < 3:
                    client.sendall(
                        b"Usage: /msg username message\n"
                    )
                    continue

                target_name = parts[1]
                private_message = parts[2]

                with clients_lock:
                    target = next(
                        (c for c, name in clients.items()
                         if name.lower() == target_name.lower()),
                        None
                    )

                if target is None:
                    client.sendall(b"User not found!\n")
                    continue

                target.sendall(
                    f"[Private] {username}: {private_message}\n"
                    .encode('utf-8')
                )

                client.sendall(
                    f"[Private to {target_name}] "
                    f"{private_message}\n".encode('utf-8')
                )
                continue

            # Normal public message
            formatted_message = f"{username}: {message}\n"

            print(formatted_message.strip())

            broadcast(formatted_message, sender=client)

    except Exception as e:
        print(f"Error with {username}: {e}")

    finally:
        remove_client(client)


# Start the server
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen()

    print("Chat Server Started!")
    print(f"Listening on {HOST}:{PORT}")
    print("Waiting for clients...")

    try:
        while True:
            client, address = server.accept()

            print(f"New connection from {address}")

            thread = threading.Thread(
                target=handle_client,
                args=(client, address)
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nShutting down server...")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
