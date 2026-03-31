import asyncio
import json
import websockets

async def test():
    uri = 'ws://localhost:42002/ws/chat?access_key=lab8-test-password'
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({'content': 'Any errors in the last hour?'}))
        response = await ws.recv()
        print(response[:1000])

asyncio.run(test())
