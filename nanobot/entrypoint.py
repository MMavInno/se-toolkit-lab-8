#!/usr/bin/env python3
"""
Entrypoint for nanobot gateway.

This script:
1. Reads config.json
2. Overrides fields from environment variables
3. Writes config.resolved.json
4. Executes nanobot gateway
"""

import json
import os
import sys


def main():
    config_path = "/app/nanobot/config.json"
    workspace_path = "/app/nanobot/workspace"
    resolved_path = "/app/nanobot/config.resolved.json"

    # Read base config
    with open(config_path, "r") as f:
        config = json.load(f)

    # Override from environment variables
    # LLM provider
    if os.environ.get("LLM_API_KEY"):
        config["providers"]["custom"]["apiKey"] = os.environ["LLM_API_KEY"]
    if os.environ.get("LLM_API_BASE_URL"):
        config["providers"]["custom"]["apiBase"] = os.environ["LLM_API_BASE_URL"]
    if os.environ.get("LLM_API_MODEL"):
        config["agents"]["defaults"]["model"] = os.environ["LLM_API_MODEL"]

    # Gateway
    if os.environ.get("NANOBOT_GATEWAY_CONTAINER_ADDRESS"):
        config["gateway"]["host"] = os.environ["NANOBOT_GATEWAY_CONTAINER_ADDRESS"]
    if os.environ.get("NANOBOT_GATEWAY_CONTAINER_PORT"):
        config["gateway"]["port"] = int(os.environ["NANOBOT_GATEWAY_CONTAINER_PORT"])

    # MCP LMS server environment
    if "tools" in config and "mcpServers" in config["tools"]:
        if "lms" in config["tools"]["mcpServers"]:
            lms_env = config["tools"]["mcpServers"]["lms"].setdefault("env", {})
            if os.environ.get("NANOBOT_LMS_BACKEND_URL"):
                lms_env["NANOBOT_LMS_BACKEND_URL"] = os.environ["NANOBOT_LMS_BACKEND_URL"]
            if os.environ.get("NANOBOT_LMS_API_KEY"):
                lms_env["NANOBOT_LMS_API_KEY"] = os.environ["NANOBOT_LMS_API_KEY"]

        # MCP WebChat server environment (for Task 2)
        if "webchat" in config["tools"]["mcpServers"]:
            webchat_env = config["tools"]["mcpServers"]["webchat"].setdefault("env", {})
            if os.environ.get("NANOBOT_WEBCHAT_UI_RELAY_URL"):
                webchat_env["NANOBOT_WEBCHAT_UI_RELAY_URL"] = os.environ["NANOBOT_WEBCHAT_UI_RELAY_URL"]
            if os.environ.get("NANOBOT_WEBCHAT_UI_RELAY_TOKEN"):
                webchat_env["NANOBOT_WEBCHAT_UI_RELAY_TOKEN"] = os.environ["NANOBOT_WEBCHAT_UI_RELAY_TOKEN"]
            # Use container-local URLs in Docker
            if os.environ.get("NANOBOT_WEBCHAT_CONTAINER_ADDRESS"):
                webchat_env["NANOBOT_WEBCHAT_UI_RELAY_URL"] = f"http://{os.environ['NANOBOT_WEBCHAT_CONTAINER_ADDRESS']}:{os.environ.get('NANOBOT_WEBCHAT_CONTAINER_PORT', '8765')}"
            if os.environ.get("NANOBOT_ACCESS_KEY"):
                webchat_env["NANOBOT_WEBCHAT_UI_RELAY_TOKEN"] = os.environ["NANOBOT_ACCESS_KEY"]

    # WebChat channel (for Task 2)
    if os.environ.get("NANOBOT_WEBCHAT_CONTAINER_ADDRESS"):
        if "channels" not in config:
            config["channels"] = {}
        config["channels"]["webchat"] = {
            "enabled": True,
            "host": os.environ["NANOBOT_WEBCHAT_CONTAINER_ADDRESS"],
            "port": int(os.environ.get("NANOBOT_WEBCHAT_CONTAINER_PORT", "8765")),
            "allowFrom": ["*"]
        }

    # Write resolved config
    with open(resolved_path, "w") as f:
        json.dump(config, f, indent=2)

    print(f"Using config: {resolved_path}", file=sys.stderr)

    # Execute nanobot gateway
    os.execvp("nanobot", ["nanobot", "gateway", "--config", resolved_path, "--workspace", workspace_path])


if __name__ == "__main__":
    main()
