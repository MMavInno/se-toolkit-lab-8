"""Entry point for running mcp_cron as a module."""

import asyncio
from mcp_cron.server import main

if __name__ == "__main__":
    asyncio.run(main())
