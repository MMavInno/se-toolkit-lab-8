# Lab 8 — Report

Paste your checkpoint evidence below. Add screenshots as image files in the repo and reference them with `![description](path)`.

## Task 1A — Bare agent

**Question 1: "What is the agentic loop?"**

**Answer:**
The agentic loop is the fundamental cycle that an AI agent follows to accomplish tasks autonomously. It typically consists of these core stages:

1. **Perceive** — Gather information from the environment (user input, files, APIs, sensors, etc.)
2. **Reason/Plan** — Analyze the information, determine goals, and decide on a course of action
3. **Act** — Execute actions using available tools (file operations, web searches, code execution, API calls, etc.)
4. **Observe** — Receive feedback from the actions taken (tool outputs, errors, new data)
5. **Iterate** — Loop back to reasoning with the new information, adjusting the plan as needed until the goal is achieved

This loop enables agents to handle multi-step tasks, adapt to unexpected results, self-correct when errors occur, and work autonomously toward complex goals.

---

**Question 2: "What labs are available in our LMS?"**

**Answer:**
Based on exploration of the workspace, the available labs are:

**Required Labs:**

1. Task 1 - Set Up the Agent (install nanobot, configure Qwen API, add MCP tools, write skill prompt)
2. Task 2 - Deploy and Connect a Web Client (Dockerize nanobot, add WebSocket channel + Flutter chat UI)
3. Task 3 - Give the Agent New Eyes (explore observability data, write log/trace MCP tools)
4. Task 4 - Diagnose a Failure and Make the Agent Proactive (investigate a failure, schedule in-chat health checks, fix a planted bug)

**Optional Labs:**

1. Task 1 - Add a Telegram Bot Client (same agent, different interface)

*Note: The agent does NOT have live LMS backend access yet — it inspected local repo files to answer.*

## Task 1B — Agent with LMS tools

**Question 1: "What labs are available?"**

**Answer:**
There is currently **1 lab** available in the LMS:

- **Lab 1** (ID: 1) - First lab

The agent used the MCP tool `mcp_lms_lms_labs` to retrieve real data from the LMS backend.

---

**Question 2: "Is the LMS backend healthy?"**

**Answer:**
Yes, the LMS backend is healthy! It's currently tracking 3 items.

The agent used the MCP tool `mcp_lms_lms_health` to check the backend status.

---

**Question 3: "Describe the architecture of the LMS system"**

**Answer:**
The agent provided a comprehensive overview:

**High-Level Components:**

- **Caddy** (port 42002): Reverse proxy + static file server
- **FastAPI** (port 42001): REST API with Swagger UI
- **PostgreSQL**: Relational database
- **pgAdmin**: Database management UI
- **Nanobot**: AI agent gateway with WebSocket
- **MCP Server**: Exposes LMS tools to the agent

**Traffic Flow:**

- Student Browser → Caddy → React SPA + API proxy → FastAPI
- FastAPI → PostgreSQL (async SQLAlchemy)
- Nanobot → FastAPI via MCP tools

**Domain Model (OBER-based):**

- **Item**: Learning content hierarchy (course → lab → task → step)
- **Learner**: Student profile
- **Interacts**: Interaction logs (learner + item + kind + timestamp)

**Authentication:**

- API: `Authorization: Bearer <API_KEY>` header
- WebSocket: `?access_key=SECRET` query parameter

## Task 1C — Skill prompt

**Question: "Show me the scores" (without specifying a lab)**

**Answer:**
The agent correctly followed the skill prompt strategy:

1. First called `lms_labs` to get available labs
2. Found one lab: "Lab 1"
3. Called `lms_pass_rates` for that lab
4. When no data was available, checked health and completion rate
5. Provided a clear response:

> Here's the current status for **Lab 1**:
>
> - **Pass rates**: No data available yet
> - **Completion rate**: 0% (0 passed out of 0 total)
> - **Top learners**: No data available
>
> It appears the lab hasn't started yet or there are no submissions recorded. The backend is healthy, but there's no learner data to display scores for.

**Skill prompt file:** `nanobot/workspace/skills/lms/SKILL.md`

The skill prompt teaches the agent:

- Which LMS tools are available and when to use each
- To call `lms_labs` first when lab is not specified
- To format numeric results (percentages, counts)
- To handle errors gracefully

## Task 2A — Deployed agent

<!-- Paste a short nanobot startup log excerpt showing the gateway started inside Docker -->

## Task 2B — Web client

<!-- Screenshot of a conversation with the agent in the Flutter web app -->

## Task 3A — Structured logging

<!-- Paste happy-path and error-path log excerpts, VictoriaLogs query screenshot -->

## Task 3B — Traces

<!-- Screenshots: healthy trace span hierarchy, error trace -->

## Task 3C — Observability MCP tools

<!-- Paste agent responses to "any errors in the last hour?" under normal and failure conditions -->

## Task 4A — Multi-step investigation

<!-- Paste the agent's response to "What went wrong?" showing chained log + trace investigation -->

## Task 4B — Proactive health check

<!-- Screenshot or transcript of the proactive health report that appears in the Flutter chat -->

## Task 4C — Bug fix and recovery

<!-- 1. Root cause identified
     2. Code fix (diff or description)
     3. Post-fix response to "What went wrong?" showing the real underlying failure
     4. Healthy follow-up report or transcript after recovery -->
