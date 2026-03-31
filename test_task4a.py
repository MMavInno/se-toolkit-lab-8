import asyncio
import json
import websockets

async def test():
    uri = 'ws://localhost:42002/ws/chat?access_key=lab8-test-password'
    async with websockets.connect(uri) as ws:
        # Trigger a request that needs database
        await ws.send(json.dumps({'content': 'What labs are available?'}))
        response = await ws.recv()
        print("=== LABS QUERY ===")
        print(response[:500])
        await asyncio.sleep(2)
        
        # Ask what went wrong
        await ws.send(json.dumps({'content': 'What went wrong?'}))
        response = await ws.recv()
        print("\n=== WHAT WENT WRONG ===")
        print(response[:1500])

asyncio.run(test())
