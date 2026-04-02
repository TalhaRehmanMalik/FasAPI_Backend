# ws_test.py
import asyncio
import websockets
import json

# Local server URL
WS_URL = "ws://127.0.0.1:8000/ai/stream"

# Replace this token with a valid JWT token from your login
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJkYXdvb2RyZWhtYW40MTA2MUBnbWFpbC5jb20iLCJleHAiOjE3Njk3OTk3NDR9.VODRo6AZ-KIyaoXczs_9_1sru1jAAFLx-RcyidCXWsE"

async def test_websocket():
    async with websockets.connect(WS_URL) as ws:
        print("[INFO] Connected to WebSocket server")

        # Step 1: Send authentication token
        await ws.send(json.dumps({"token": TOKEN}))
        print("[INFO] Authentication token sent")

        # Step 2: Send AI query
        query = "Explain how FastAPI WebSockets work."
        await ws.send(json.dumps({"query": query}))
        print(f"[INFO] Query sent: {query}")

        print("[INFO] Waiting for streaming response...")

        # Step 3: Receive streaming chunks
        while True:
            try:
                message = await ws.recv()
                data = json.loads(message)

                if data["type"] == "chunk":
                    print(f"[CHUNK] {data['data']}")
                elif data["type"] == "done":
                    print(f"[DONE] Full response received:\n{data['data']}")
                    break
            except websockets.ConnectionClosed:
                print("[ERROR] Connection closed by server")
                break

# Run the async function
asyncio.run(test_websocket())

