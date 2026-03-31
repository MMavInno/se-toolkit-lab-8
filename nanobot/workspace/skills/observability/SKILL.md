---
name: observability
description: Use observability tools to investigate system health and errors
always: true
---

# Observability Skills

You have access to VictoriaLogs and VictoriaTraces via MCP tools. Use these skills to investigate system health and diagnose failures.

## Available Observability Tools

| Tool | Purpose | Parameters |
|------|---------|------------|
| `logs_search` | Search logs using LogsQL query | `query` (LogsQL string), `limit` (1-100) |
| `logs_error_count` | Count errors per service | `minutes` (1-1440), `service` (optional) |
| `traces_list` | List recent traces | `service` (optional), `limit` (1-100) |
| `traces_get` | Fetch specific trace by ID | `trace_id` (required) |

## Investigation Strategy

### When user asks about errors or system health:

1. **Start with error count** — Call `logs_error_count` with a recent time window (e.g., 10 minutes for recent issues, 60 minutes for general health)
2. **If errors found** — Call `logs_search` to see the actual error messages
3. **Extract trace ID** — Look for `trace_id` in the log entries
4. **Fetch the trace** — Call `traces_get` with the trace ID to see the full request flow
5. **Summarize findings** — Explain what went wrong in plain language

### LogsQL Query Tips:

- Filter by time: `_time:10m` (last 10 minutes), `_time:1h` (last hour)
- Filter by severity: `severity:ERROR`, `severity:WARN`
- Filter by service: `service.name:"Learning Management Service"`
- Combine filters: `_time:10m service.name:"Learning Management Service" severity:ERROR`

### Response Format:

- **Be concise** — Summarize findings, don't dump raw JSON
- **Include evidence** — Mention specific log entries and trace spans
- **Explain impact** — What service is affected, what operations are failing
- **Suggest next steps** — What the user might want to do next

## Example Interactions

### User: "Any errors in the last 10 minutes?"

**Correct flow:**
1. Call `logs_error_count(minutes=10)`
2. If count > 0, call `logs_search(query="_time:10m severity:ERROR", limit=5)`
3. Extract trace_id from logs if present
4. Call `traces_get(trace_id="...")` if trace_id found
5. Summarize: "Found X errors in the last 10 minutes. The errors are coming from [service]. The issue appears to be [root cause]."

### User: "What went wrong?"

**Correct flow:**
1. Call `logs_error_count(minutes=10, service="Learning Management Service")`
2. Call `logs_search(query="_time:10m service.name:\"Learning Management Service\" severity:ERROR", limit=10)`
3. Look for trace_id in log entries
4. Call `traces_get(trace_id="...")` to see full failure path
5. Summarize the failure: which service, which operation, what error

### User: "Show me recent traces"

**Correct flow:**
1. Call `traces_list(limit=5)`
2. Summarize: "Here are the 5 most recent traces: [list with trace_id, service, span count]"

## Important Notes

- VictoriaLogs is at `http://localhost:42010`
- VictoriaTraces is at `http://localhost:42011`
- Always use recent time windows (`_time:10m` or `_time:1h`) unless investigating historical issues
- If no errors found, report that the system appears healthy
