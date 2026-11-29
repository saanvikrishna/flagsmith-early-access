#!/usr/bin/env python3
"""One-tool MCP server for the leanest runs: exposes `ea` (ea.sh) and nothing else.

A general shell tool costs an agent a few thousand tokens of tool description on every model call.
This server's whole surface is one tool with a one-line description, so a full grant fits in a few
thousand tokens. It runs ea.sh with the given arguments and returns its output unchanged.

    claude --strict-mcp-config --mcp-config '{"mcpServers":{"ea":{"command":"python3","args":["<path>/ea_tool.py"]}}}' --tools ""
"""
import json
import os
import shlex
import shutil
import subprocess
import sys

EA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ea.sh")
BASH = os.environ.get("EA_BASH") or shutil.which("bash") or "bash"
TOOL = {
    "name": "ea",
    "description": "Run ea.sh, e.g. `issue 42`, `grant <flag> org:<customer> --expires YYYY-MM-DD`, `audit`.",
    "inputSchema": {"type": "object", "properties": {"args": {"type": "string"}}, "required": ["args"]},
}


def run(args: str) -> str:
    p = subprocess.run([BASH, EA, *shlex.split(args)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return (p.stdout + p.stderr).strip() or f"(no output, exit {p.returncode})"


def main() -> None:
    for line in sys.stdin:
        try:
            m = json.loads(line)
        except ValueError:
            continue
        mid, method = m.get("id"), m.get("method")
        if method == "initialize":
            res = {"protocolVersion": m["params"].get("protocolVersion", "2024-11-05"),
                   "capabilities": {"tools": {}}, "serverInfo": {"name": "ea", "version": "1.0.0"}}
        elif method == "tools/list":
            res = {"tools": [TOOL]}
        elif method == "tools/call":
            res = {"content": [{"type": "text", "text": run(m["params"].get("arguments", {}).get("args", ""))}]}
        elif mid is None:
            continue  # notification
        else:
            res = {}
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
