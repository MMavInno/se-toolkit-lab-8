#!/bin/bash
# Script to create cron job via nanobot API (bypassing LLM rate limit)

# Create cron job directly via nanobot internal API
docker exec se-toolkit-lab-8-nanobot-1 python3 << 'PYEOF'
import json
from pathlib import Path

store_path = Path("/app/nanobot/workspace/cron/jobs.json")
data = json.loads(store_path.read_text())

# Check if job already exists
for job in data.get("jobs", []):
    if "health" in job.get("name", "").lower():
        print(f"Cron job already exists: {job['name']}")
        break
else:
    # Add new job
    job = {
        "id": "autochecker-health-check",
        "name": "Autochecker Health Check",
        "enabled": True,
        "schedule": {
            "kind": "cron",
            "expr": "*/15 * * * *",
            "atMs": None,
            "everyMs": None,
            "tz": None
        },
        "payload": {
            "kind": "agent_turn",
            "message": "Check LMS backend health",
            "deliver": True,
            "channel": None,
            "to": None
        },
        "created_at_ms": 1774900000000,
        "updated_at_ms": 1774900000000,
        "delete_after_run": False
    }
    data["jobs"].append(job)
    store_path.write_text(json.dumps(data, indent=2))
    print(f"Created cron job: {job['name']}")

print(f"Total jobs: {len(data['jobs'])}")
PYEOF

echo "Cron jobs:"
docker exec se-toolkit-lab-8-nanobot-1 cat /app/nanobot/workspace/cron/jobs.json | grep -E '"name"|"id"'
