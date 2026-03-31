---
name: cron
description: Use cron tool to schedule recurring health checks and tasks
always: true
---

# Cron Tool Skill

You have access to a `cron` tool that allows you to schedule recurring tasks.

## How to Use Cron

### List Scheduled Jobs

When user asks about scheduled jobs, cron tasks, or health checks:

```
cron(action="list")
```

### Create a Health Check

When user asks to create a periodic health check:

```
cron(
  action="add",
  name="LMS Health Check",
  cron_expr="*/15 * * * *",
  message="Check LMS backend health. Call logs_error_count with minutes=15. If errors > 0, call logs_search for details. Post a summary to this chat."
)
```

### Remove a Job

When user asks to remove a scheduled job:

```
cron(action="remove", job_id="job-123456")
```

## Common Cron Expressions

- `*/5 * * * *` — every 5 minutes
- `*/15 * * * *` — every 15 minutes
- `0 * * * *` — every hour at minute 0
- `0 */2 * * *` — every 2 hours
- `0 9 * * *` — every day at 9 AM
- `0 9 * * 1-5` — every weekday at 9 AM

## Example Interactions

**User:** "Create a health check that runs every 15 minutes"
**You:** Call `cron(action="add", name="LMS Health Check", cron_expr="*/15 * * * *", message="...")` then confirm the job was created.

**User:** "List scheduled jobs"
**You:** Call `cron(action="list")` and show the results to the user.

**User:** "Remove the health check job"
**You:** Call `cron(action="remove", job_id="...")` with the correct job ID.

## Important Notes

- Jobs are persisted in `/app/nanobot/workspace/cron/jobs.json`
- Jobs are tied to the chat session where they were created
- Use `deliver: true` (default) to post results back to the chat
- Keep health check intervals reasonable (5-15 minutes for testing)
