#!/usr/bin/env python3
"""
Ready APIs MCP stdio bridge.

For MCP clients that only support local stdio (not remote HTTP),
this script proxies requests to the Ready APIs MCP endpoint.

Usage:
    READYAPIS_API_KEY=your_key python3 stdio.py

Or download directly:
    curl https://readyapis.com/mcp/stdio.py -o readyapis_mcp.py
    READYAPIS_API_KEY=your_key python3 readyapis_mcp.py
"""
import os, sys, json, urllib.request, urllib.error

API_KEY = os.environ.get("READYAPIS_API_KEY", "")
MCP_URL = os.environ.get("READYAPIS_MCP_URL", "https://readyapis.com/mcp")

def send(payload: dict) -> dict:
    body = json.dumps(payload).encode()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"
    req = urllib.request.Request(MCP_URL, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode()
            # Handle SSE: strip "data: " prefix if present
            if raw.startswith("data:"):
                raw = "\n".join(
                    line[6:] for line in raw.splitlines() if line.startswith("data:")
                )
            return json.loads(raw)
    except urllib.error.HTTPError as e:
        return {"jsonrpc": "2.0", "error": {"code": e.code, "message": e.reason}}
    except Exception as e:
        return {"jsonrpc": "2.0", "error": {"code": -32000, "message": str(e)}}

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        result = send(payload)
        sys.stdout.write(json.dumps(result) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
