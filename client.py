
import socket
import threading

HOST = '127.0.0.1'
PORT = 5000


# Receive messages from the server
def receive_messages(client):
    while True:
        try:
            message = client.recv(4096)

            if not message:
                print("\nDisconnected from server.")
                break

            print(message.decode('utf-8'), end='', flush=True)

        except:
            print("\nConnection lost.")
            break


# Start the client
def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        print("Connected to Chat Server!")

        username = input("Enter your username: ").strip()

        if not username:
            print("Username cannot be empty.")
            client.close()
            return

        client.sendall(username.encode('utf-8'))

        # Receive messages in the background
        receive_thread = threading.Thread(
            target=receive_messages,
            args=(client,),
            daemon=True
        )

        receive_thread.start()

        print("\nYou can start chatting!")
        print("Commands: /users, /msg username message, /quit\n")

        while True:
            message = input()

            if not message:
                continue

            client.sendall(message.encode('utf-8'))

            if message == "/quit":
                break

    except ConnectionRefusedError:
        print("Cannot connect! Make sure the server is running.")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        client.close()


if __name__ == "__main__":
    start_client()
