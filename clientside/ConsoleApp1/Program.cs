using System;
using System.Net.Sockets;
using System.Text;

class Program
{
    static async Task Main()
    {
        TcpClient client = new TcpClient();

        try
        {
            // Connect to the server
            await client.ConnectAsync("127.0.0.1", 5000);

            Console.WriteLine("Connected to Chat Server!");

            NetworkStream stream = client.GetStream();

            StreamReader reader = new StreamReader(stream, Encoding.UTF8);

            StreamWriter writer = new StreamWriter(stream, Encoding.UTF8)
            {
                AutoFlush = true
            };

            // Enter username
            Console.Write("Enter your username: ");

            string username = Console.ReadLine() ?? "Anonymous";

            // Send username to server
            await writer.WriteLineAsync(username);

            // Receive messages in the background
            Task receiveTask = Task.Run(async () =>
            {
                try
                {
                    while (true)
                    {
                        string? message = await reader.ReadLineAsync();

                        if (message == null)
                            break;

                        Console.WriteLine(message);
                    }
                }
                catch
                {
                    Console.WriteLine("Disconnected from server.");
                }
            });

            Console.WriteLine("\nYou can start chatting!");
            Console.WriteLine("Type /quit to leave.\n");

            // Send messages
            while (true)
            {
                string? message = Console.ReadLine();

                if (message == null || message.ToLower() == "/quit")
                    break;

                await writer.WriteLineAsync(message);
            }

            client.Close();

            await receiveTask;
        }
        catch (Exception ex)
        {
            Console.WriteLine($"Error: {ex.Message}");
        }
    }
}