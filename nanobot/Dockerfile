# Dockerfile for nanobot gateway
# Build dependencies in image, use volumes for source code

ARG REGISTRY_PREFIX_DOCKER_HUB
FROM ${REGISTRY_PREFIX_DOCKER_HUB}astral/uv:python3.14-bookworm-slim AS builder
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy
ENV UV_NO_DEV=1
ENV UV_PYTHON_DOWNLOADS=0

WORKDIR /app

# Copy root workspace files
COPY pyproject.toml uv.lock ./

# Copy all source directories for build
COPY nanobot/ ./nanobot/
COPY mcp/ ./mcp/
COPY nanobot-websocket-channel/ ./nanobot-websocket-channel/
COPY wiki/ ./wiki/
COPY lab/ ./lab/
COPY contributing/ ./contributing/

# Sync nanobot dependencies and install mcp-obs, mcp-lms, mcp-cron, mcp-webchat, nanobot-webchat into the venv
RUN --mount=type=cache,target=/root/.cache/uv \
    cd /app/nanobot && uv sync --frozen --no-dev && \
    uv pip install /app/mcp/mcp-obs && \
    uv pip install /app/mcp/mcp-lms && \
    uv pip install /app/mcp/mcp-cron && \
    uv pip install /app/nanobot-websocket-channel/mcp-webchat && \
    uv pip install /app/nanobot-websocket-channel/nanobot-webchat

# ---
# Stage 2: final image
# ---

ARG REGISTRY_PREFIX_DOCKER_HUB
FROM ${REGISTRY_PREFIX_DOCKER_HUB}python:3.14.2-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV LANG=C.UTF-8
ENV XDG_CACHE_HOME=/home/nonroot/.cache

# Setup non-root user
RUN groupadd --system --gid 999 nonroot \
    && useradd --system --gid 999 --uid 999 --create-home nonroot

# Copy venv from builder
COPY --from=builder --chown=nonroot:nonroot /app/.venv /app/.venv

# Copy source directories for live editing
COPY --chown=nonroot:nonroot nanobot/ /app/nanobot/
COPY --chown=nonroot:nonroot mcp/ /app/mcp/
COPY --chown=nonroot:nonroot nanobot-websocket-channel/ /app/nanobot-websocket-channel/
COPY --chown=nonroot:nonroot wiki/ /app/wiki/
COPY --chown=nonroot:nonroot lab/ /app/lab/
COPY --chown=nonroot:nonroot contributing/ /app/contributing/

# Create cron directory with correct permissions
RUN mkdir -p /app/nanobot/workspace/cron && chown nonroot:nonroot /app/nanobot/workspace/cron

# Add venv to PATH
ENV PATH="/app/.venv/bin:$PATH"

WORKDIR /app/nanobot

USER nonroot

# Run the entrypoint
CMD ["python", "/app/nanobot/entrypoint.py"]
