import asyncio
import json
import websockets
import sys

async def test():
    try:
        uri = "ws://localhost:42002/ws/chat?access_key=lab8-test-password"
        async with websockets.connect(uri) as ws:
            await ws.send(json.dumps({"content": "Hello"}))
            response = await asyncio.wait_for(ws.recv(), timeout=25)
            print("PASS: Response received")
            print("Response:", response[:200] if len(response) > 200 else response)
    except websockets.exceptions.ConnectionClosed as e:
        print(f"FAIL: Connection closed - {e}")
    except Exception as e:
        print(f"FAIL: {e}")

if __name__ == "__main__":
    asyncio.run(test())
