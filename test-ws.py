import asyncio
import json
import websockets

async def test():
    uri = 'ws://localhost:42002/ws/chat?access_key=lab8-test-password'
    async with websockets.connect(uri) as ws:
        print("Connected! Sending message...")
        await ws.send(json.dumps({'content': 'List scheduled cron jobs'}))
        print("Waiting for response...")
        response = await ws.recv()
        print(f"Response: {response[:500]}")

asyncio.run(test())
