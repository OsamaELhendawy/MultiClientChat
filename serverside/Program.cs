using System;
using System.Collections.Concurrent;
using System.Net;
using System.Net.Sockets;
using System.Text;

class Program
{
    // Store all connected clients
    static ConcurrentDictionary<TcpClient, ClientInfo> clients = new();

    static async Task Main()
    {
        // Create server on port 5000
        TcpListener server = new TcpListener(IPAddress.Any, 5000);

        server.Start();

        Console.WriteLine("Chat Server Started...");
        Console.WriteLine("Waiting for clients...");

        while (true)
        {
            // Accept a new client
            TcpClient client = await server.AcceptTcpClientAsync();

            Console.WriteLine("New connection received!");

            // Handle each client independently
            _ = HandleClientAsync(client);
        }
    }

    static async Task HandleClientAsync(TcpClient client)
    {
        string? username = null;

        try
        {
            NetworkStream stream = client.GetStream();

            StreamReader reader = new StreamReader(stream, Encoding.UTF8);

            StreamWriter writer = new StreamWriter(stream, Encoding.UTF8)
            {
                AutoFlush = true
            };

            // First message received is the username
            username = await reader.ReadLineAsync();

            if (string.IsNullOrWhiteSpace(username))
                return;

            ClientInfo clientInfo = new ClientInfo(username, writer);

            clients.TryAdd(client, clientInfo);

            Console.WriteLine($"{username} joined the chat!");

            Broadcast($"{username} joined the chat!");

            // Receive messages continuously
            while (true)
            {
                string? message = await reader.ReadLineAsync();

                // Null means the client disconnected
                if (message == null)
                    break;

                string formattedMessage = $"{username}: {message}";

                Console.WriteLine(formattedMessage);

                // Send message to all connected clients
                Broadcast(formattedMessage);
            }
        }
        catch (Exception ex)
        {
            Console.WriteLine($"Connection error: {ex.Message}");
        }
        finally
        {
            clients.TryRemove(client, out _);

            client.Close();

            if (!string.IsNullOrWhiteSpace(username))
            {
                Console.WriteLine($"{username} left the chat!");

                Broadcast($"{username} left the chat!");
            }
        }
    }

    static void Broadcast(string message)
    {
        foreach (var client in clients.Values)
        {
            try
            {
                lock (client.WriteLock)
                {
                    client.Writer.WriteLine(message);
                }
            }
            catch
            {
                // Ignore disconnected clients
            }
        }
    }
}

// Information about each connected client
class ClientInfo
{
    public string Username { get; set; }

    public StreamWriter Writer { get; set; }

    public object WriteLock { get; } = new object();

    public ClientInfo(string username, StreamWriter writer)
    {
        Username = username;
        Writer = writer;
    }
}