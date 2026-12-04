# Multi-Client Chat Application

A simple multi-client chat application developed using **Python TCP Sockets** and **Multithreading**. It allows multiple clients to connect to a central server and communicate with each other in real time.

## Features

- Multiple clients can connect to the server simultaneously.
- Send public messages to all connected clients.
- Send private messages to a specific user.
- Display the list of currently connected users.
- Disconnect from the server using a command.
- Each client is handled using a separate thread.

## Technologies Used

- Python 3
- Socket Programming
- TCP Protocol
- Multithreading

## Project Structure

```text
MultiClientChat/
│
├── server.py
├── client.py
└──  README.md
```

## Requirements

- Python 3 installed.
- Windows, Linux, or macOS.
- A terminal or command prompt.

No external Python libraries are required.

## How to Run

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd MultiClientChat
```

### 2. Start the Server

Open a terminal and run:

```bash
python server.py
```

The server will start listening for incoming connections on port `5000`.

**Keep the server terminal running.**

### 3. Start a Client

Open another terminal in the project directory and run:

```bash
python client.py
```

Enter a username when prompted.

### 4. Connect Multiple Clients

To connect more users, open additional terminals and run:

```bash
python client.py
```

Each terminal represents a separate client.

## Available Commands

| Command | Description |
|---|---|
| `/users` | Display all connected users. |
| `/msg username message` | Send a private message to a specific user. |
| `/quit` | Disconnect from the chat server. |

You can also type a normal message to send it to all connected users.

## Notes

- The server must be running before clients can connect.
- The default server address is `127.0.0.1` on the client side.
- The default port is `5000`.
- To test multiple clients, run each client in a separate terminal window.

## Author

Developed as a Distributed Systems course project.
