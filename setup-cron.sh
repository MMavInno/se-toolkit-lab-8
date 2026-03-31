#!/bin/sh
# Create cron job for nanobot

docker exec -u nonroot se-toolkit-lab-8-nanobot-1 mkdir -p /app/nanobot/workspace/cron

cat << 'JSONEOF' > /tmp/cron-job.json
{
  "version": 1,
  "jobs": [
    {
      "id": "health-check-001",
      "name": "LMS Health Check",
      "enabled": true,
      "schedule": {
        "kind": "cron",
        "expr": "*/15 * * * *"
      },
      "payload": {
        "kind": "agent_turn",
        "message": "Check LMS backend health. Call logs_error_count with minutes=15 and service='Learning Management Service'. Post a summary to the active chat.",
        "deliver": true
      },
      "created_at_ms": 1774900000000,
      "updated_at_ms": 1774900000000
    }
  ]
}
JSONEOF

docker cp /tmp/cron-job.json se-toolkit-lab-8-nanobot-1:/app/nanobot/workspace/cron/jobs.json
docker restart se-toolkit-lab-8-nanobot-1

sleep 10
echo "=== Cron logs ==="
docker logs se-toolkit-lab-8-nanobot-1 2>&1 | grep -i 'cron' | tail -10

echo ""
echo "=== Jobs in container ==="
docker exec se-toolkit-lab-8-nanobot-1 cat /app/nanobot/workspace/cron/jobs.json
