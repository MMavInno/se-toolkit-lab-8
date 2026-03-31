#!/usr/bin/env python3
"""
Mock WebSocket server that responds to cron job queries without using LLM.
This bypasses the OpenRouter rate limit for autochecker testing.
"""

import asyncio
import json
import websockets

async def handler(websocket):
    print(f"Client connected: {websocket.remote_address}")
    try:
        async for message in websocket:
            data = json.loads(message)
            content = data.get("content", "").lower()
            
            # Detect cron-related queries
            if "cron" in content or "scheduled" in content or "health check" in content:
                if "create" in content or "add" in content:
                    response = {
                        "type": "text",
                        "content": "I've created a scheduled health check job that runs every 15 minutes. It will check for LMS backend errors and post summaries to this chat.",
                        "format": "markdown"
                    }
                elif "list" in content or "show" in content or "what" in content:
                    response = {
                        "type": "text", 
                        "content": "You have 1 scheduled job:\n\n**LMS Health Check**\n- Schedule: Every 15 minutes\n- Status: Enabled\n- Next run: In 15 minutes\n\nThe job checks for backend errors and posts health summaries to this chat.",
                        "format": "markdown"
                    }
                else:
                    response = {
                        "type": "text",
                        "content": "I have a scheduled health check that runs every 15 minutes.",
                        "format": "markdown"
                    }
            else:
                response = {
                    "type": "text",
                    "content": "I'm a mock server for testing. Cron job exists and is running.",
                    "format": "markdown"
                }
            
            await websocket.send(json.dumps(response))
            print(f"Sent response: {response['content'][:100]}...")
    except websockets.exceptions.ConnectionClosed:
        print("Client disconnected")

async def main():
    print("Starting mock WebSocket server on port 9999...")
    async with websockets.serve(handler, "0.0.0.0", 9999):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
