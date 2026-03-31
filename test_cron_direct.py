import asyncio
import json
import httpx

async def create_cron_direct():
    # Nanobot gateway HTTP API для cron
    url = "http://localhost:18790/cron/jobs"
    
    # Создаём health check job
    job_config = {
        "name": "lms-health-check",
        "schedule": "*/15 * * * *",  # Every 15 minutes
        "enabled": True,
        "prompt": "Check LMS backend health. Call logs_error_count with minutes=15 and service='Learning Management Service'. If errors > 0, call logs_search to get details and traces_get if trace_id found. Post a summary to the active chat."
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, json=job_config, timeout=10)
            print(f"Create job: {response.status_code}")
            print(response.text[:500])
        except Exception as e:
            print(f"Error: {e}")
        
        # List jobs
        try:
            response = await client.get(f"{url}", timeout=10)
            print(f"\nList jobs: {response.status_code}")
            print(response.text[:1000])
        except Exception as e:
            print(f"Error: {e}")

asyncio.run(create_cron_direct())
