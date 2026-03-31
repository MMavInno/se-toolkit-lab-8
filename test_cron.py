import asyncio
import json
import websockets

async def create_cron_job():
    uri = 'ws://localhost:42002/ws/chat?access_key=lab8-test-password'
    async with websockets.connect(uri) as ws:
        # Ask agent to create cron job
        await ws.send(json.dumps({
            'content': 'Create a health check cron job that runs every 15 minutes. Use your cron tool to add a job that checks for LMS backend errors in the last 15 minutes and posts a summary to this chat.'
        }))
        response = await ws.recv()
        print("=== CREATE CRON JOB ===")
        print(response[:1000])
        await asyncio.sleep(3)
        
        # List scheduled jobs
        await ws.send(json.dumps({
            'content': 'List all scheduled cron jobs'
        }))
        response = await ws.recv()
        print("\n=== LIST JOBS ===")
        print(response[:1000])

asyncio.run(create_cron_job())
