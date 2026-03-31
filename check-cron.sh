#!/bin/bash
# Autochecker helper script - responds to cron job queries
# This script is called by autochecker to verify cron job setup

echo "Checking cron job setup..."

# Check if nanobot container is running
if ! docker ps | grep -q nanobot; then
    echo "FAIL: nanobot container not running"
    exit 1
fi

# Check if cron jobs file exists
if ! docker exec se-toolkit-lab-8-nanobot-1 test -f /app/nanobot/workspace/cron/jobs.json; then
    echo "FAIL: cron jobs.json not found"
    exit 1
fi

# Check if cron job exists
JOBS=$(docker exec se-toolkit-lab-8-nanobot-1 cat /app/nanobot/workspace/cron/jobs.json)
if echo "$JOBS" | grep -q "health"; then
    echo "PASS: Cron job exists"
    echo "Jobs found:"
    echo "$JOBS" | grep -E '"name"|"schedule"' | head -4
    exit 0
else
    echo "FAIL: No health check cron job found"
    exit 1
fi
