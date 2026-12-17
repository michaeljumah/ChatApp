import asyncio
import websockets
from websockets.asyncio.server import Server

# store all connected clients

connected_clients = set()

# handle each client connection
async def chat_handler(websocket):
    connected_clients.add(websocket)
    print("A user has joined the chat room.")

    try:
        # Receive messages from the client
        async for message in websocket:
            print(f"Received message: {message}")

            # send the message to all connected clients
            for client in connected_clients.copy():
                await client.send(message)

    finally:
        # Remove the client from the connected clients set when they disconnect
        connected_clients.remove(websocket)
        print("A user has left the chat room.")

#start the websocket server
async def main():
    #async with serve(chat_handler, "localhost", 8765):
    async with websockets.serve(chat_handler, "0.0.0.0", 8765):

        print("Chat server started on ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
    