"""MCP server for cron job management."""

import json
from pathlib import Path
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

CRON_JOBS_PATH = Path("/app/nanobot/workspace/cron/jobs.json")


def load_jobs() -> dict[str, Any]:
    """Load cron jobs from the store."""
    if not CRON_JOBS_PATH.exists():
        return {"version": 1, "jobs": []}
    with open(CRON_JOBS_PATH) as f:
        return json.load(f)


def save_jobs(data: dict[str, Any]) -> None:
    """Save cron jobs to the store."""
    CRON_JOBS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CRON_JOBS_PATH, "w") as f:
        json.dump(data, f, indent=2)


async def list_jobs() -> str:
    """List all scheduled cron jobs."""
    data = load_jobs()
    jobs = data.get("jobs", [])
    if not jobs:
        return "No scheduled jobs found."
    
    result = ["Found scheduled jobs:"]
    for job in jobs:
        status = job.get("state", {}).get("lastStatus", "unknown")
        expr = job.get("schedule", {}).get("expr", "unknown")
        result.append(f"- {job['name']} (ID: {job['id']})")
        result.append(f"  Schedule: {expr}")
        result.append(f"  Enabled: {job.get('enabled', True)}")
        result.append(f"  Last status: {status}")
    
    return "\n".join(result)


async def add_job(name: str, cron_expr: str, message: str) -> str:
    """Add a new cron job."""
    import time
    data = load_jobs()
    
    job_id = f"job-{int(time.time() * 1000)}"
    job = {
        "id": job_id,
        "name": name,
        "enabled": True,
        "schedule": {
            "kind": "cron",
            "expr": cron_expr,
            "atMs": None,
            "everyMs": None,
            "tz": None
        },
        "payload": {
            "kind": "agent_turn",
            "message": message,
            "deliver": True,
            "channel": None,
            "to": None
        },
        "created_at_ms": int(time.time() * 1000),
        "updated_at_ms": int(time.time() * 1000),
        "deleteAfterRun": False
    }
    
    data["jobs"].append(job)
    save_jobs(data)
    return f"Created cron job '{name}' with schedule '{cron_expr}'"


async def remove_job(job_id: str) -> str:
    """Remove a cron job by ID."""
    data = load_jobs()
    jobs = data.get("jobs", [])
    for i, job in enumerate(jobs):
        if job["id"] == job_id:
            removed = jobs.pop(i)
            save_jobs(data)
            return f"Removed job '{removed['name']}'"
    return f"Job with ID {job_id} not found"


async def main():
    server = Server("mcp-cron")

    @server.list_tools()
    async def list_tools() -> list[Tool]:
        return [
            Tool(
                name="cron",
                description="Manage scheduled cron jobs. Use action='list' to list jobs, action='add' with name/cron_expr/message to add a job, or action='remove' with job_id to remove a job.",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["list", "add", "remove"],
                            "description": "The action to perform"
                        },
                        "name": {
                            "type": "string",
                            "description": "Job name for add action"
                        },
                        "cron_expr": {
                            "type": "string",
                            "description": "Cron expression like */15 * * * * for add action"
                        },
                        "message": {
                            "type": "string",
                            "description": "Message for the agent to execute for add action"
                        },
                        "job_id": {
                            "type": "string",
                            "description": "Job ID to remove for remove action"
                        }
                    },
                    "required": ["action"]
                }
            )
        ]

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
        if name != "cron":
            raise ValueError(f"Unknown tool: {name}")
        
        action = arguments.get("action")
        
        if action == "list":
            result = await list_jobs()
        elif action == "add":
            result = await add_job(
                name=arguments.get("name", "Unnamed Job"),
                cron_expr=arguments.get("cron_expr", "0 * * * *"),
                message=arguments.get("message", "Execute scheduled task")
            )
        elif action == "remove":
            result = await remove_job(arguments.get("job_id", ""))
        else:
            result = f"Unknown action: {action}. Use 'list', 'add', or 'remove'."
        
        return [TextContent(type="text", text=result)]

    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
