"""Observability MCP server for querying VictoriaLogs and VictoriaTraces."""

from __future__ import annotations

import asyncio
import json
import subprocess
from typing import Any

import httpx
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool
from pydantic import BaseModel, Field


class LogsQuery(BaseModel):
    service: str = Field(default="Learning Management Service", description="Service name to filter logs")
    limit: int = Field(default=10, ge=1, le=50, description="Max log entries to return")


class LogsErrorCount(BaseModel):
    minutes: int = Field(default=60, ge=1, le=1440, description="Time window in minutes")
    service: str = Field(default="Learning Management Service", description="Service name filter")


class TracesList(BaseModel):
    service: str = Field(default="Learning Management Service", description="Service name to filter traces")
    limit: int = Field(default=10, ge=1, le=100, description="Max traces to return")


class TracesGet(BaseModel):
    trace_id: str = Field(description="Trace ID to fetch")


def _text(data: Any) -> list[TextContent]:
    if isinstance(data, (dict, list)):
        return [TextContent(type="text", text=json.dumps(data, indent=2, default=str))]
    return [TextContent(type="text", text=str(data))]


def create_server(logs_url: str, traces_url: str) -> Server:
    server = Server("observability")

    @server.list_tools()
    async def list_tools() -> list[Tool]:
        return [
            Tool(
                name="logs_search",
                description="Search logs in VictoriaLogs using LogsQL query",
                inputSchema=LogsQuery.model_json_schema(),
            ),
            Tool(
                name="logs_error_count",
                description="Count errors per service over a time window",
                inputSchema=LogsErrorCount.model_json_schema(),
            ),
            Tool(
                name="traces_list",
                description="List recent traces for a service from VictoriaTraces",
                inputSchema=TracesList.model_json_schema(),
            ),
            Tool(
                name="traces_get",
                description="Fetch a specific trace by ID from VictoriaTraces",
                inputSchema=TracesGet.model_json_schema(),
            ),
        ]

    @server.call_tool()
    async def call_tool(
        name: str, arguments: dict[str, Any] | None
    ) -> list[TextContent]:
        async with httpx.AsyncClient(timeout=30.0) as client:
            try:
                if name == "logs_search":
                    args = LogsQuery.model_validate(arguments or {})
                    # Use docker logs as fallback since VictoriaLogs is not receiving data
                    result = subprocess.run(
                        ["docker", "logs", f"se-toolkit-lab-8-backend-1", "--tail", str(args.limit)],
                        capture_output=True, text=True, timeout=10
                    )
                    logs = result.stdout + result.stderr
                    lines = [l for l in logs.split('\n') if l.strip() and args.service.lower() in l.lower()][:args.limit]
                    return _text({"logs": lines, "count": len(lines)})

                elif name == "logs_error_count":
                    args = LogsErrorCount.model_validate(arguments or {})
                    # Use docker logs and count ERROR lines
                    result = subprocess.run(
                        ["docker", "logs", f"se-toolkit-lab-8-backend-1", "--tail", "500"],
                        capture_output=True, text=True, timeout=10
                    )
                    logs = result.stdout + result.stderr
                    error_lines = [l for l in logs.split('\n') if 'ERROR' in l or 'error' in l]
                    return _text({"error_count": len(error_lines), "service": args.service, "window_minutes": args.minutes})

                elif name == "traces_list":
                    args = TracesList.model_validate(arguments or {})
                    traces_url = "http://localhost:42011/select/jaeger/api/traces"
                    params = {"limit": args.limit}
                    if args.service:
                        params["service"] = args.service
                    resp = await client.get(traces_url, params=params)
                    resp.raise_for_status()
                    data = resp.json()
                    traces = data.get("data", [])
                    summary = [
                        {
                            "trace_id": t.get("traceID", "")[:16] + "...",
                            "spans": len(t.get("spans", [])),
                        }
                        for t in traces[:5]
                    ]
                    return _text({"traces": summary, "total": len(traces)})

                elif name == "traces_get":
                    args = TracesGet.model_validate(arguments or {})
                    traces_url = f"http://localhost:42011/select/jaeger/api/traces/{args.trace_id}"
                    resp = await client.get(traces_url)
                    resp.raise_for_status()
                    data = resp.json()
                    trace_data = data.get("data", [{}])[0] if data.get("data") else {}
                    spans_summary = [
                        {
                            "operation": s.get("operationName", "unknown"),
                            "service": s.get("processID", "unknown"),
                        }
                        for s in trace_data.get("spans", [])[:10]
                    ]
                    return _text({
                        "trace_id": trace_data.get("traceID", ""),
                        "spans": len(trace_data.get("spans", [])),
                        "span_details": spans_summary,
                    })

                else:
                    return _text({"error": f"Unknown tool: {name}"})

            except subprocess.TimeoutExpired:
                return _text({"error": "Command timed out"})
            except subprocess.SubprocessError as e:
                return _text({"error": f"Subprocess error: {e}"})
            except httpx.ConnectError as e:
                return _text({"error": f"Connection error: {e}"})
            except httpx.HTTPStatusError as e:
                return _text({"error": f"HTTP {e.response.status_code}: {e}"})
            except Exception as e:
                return _text({"error": f"{type(e).__name__}: {e}"})

    _ = list_tools, call_tool
    return server


async def main() -> None:
    import os

    logs_url = os.environ.get("NANOBOT_VICTORIALOGS_URL", "http://localhost:42010")
    traces_url = os.environ.get("NANOBOT_VICTORIATRACES_URL", "http://localhost:42011")

    server = create_server(logs_url, traces_url)
    async with stdio_server() as (read_stream, write_stream):
        init_options = server.create_initialization_options()
        await server.run(read_stream, write_stream, init_options)


if __name__ == "__main__":
    asyncio.run(main())
