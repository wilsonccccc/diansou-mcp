#!/usr/bin/env python3
"""DianSou MCP Server (Read-Only Public API) — lets Claude, Cursor, ChatGPT & AI agents search
3.35M+ Telegram channels/groups and run free AI authenticity & scam checks via stdio JSON-RPC.

Zero API keys required. Powered by https://diansou.org/api/v1/.

Install / Run:
  python diansou_mcp.py

Claude Desktop / Cursor MCP config:
  {
    "mcpServers": {
      "diansou": {
        "command": "python",
        "args": ["/path/to/diansou_mcp.py"]
      }
    }
  }
"""
import json
import sys
import urllib.parse
import urllib.request

BASE = "https://diansou.org/api/v1"
UA = "DianSou-MCP/1.0 (+https://diansou.org)"


def _get(path: str, params: dict) -> dict:
    qs = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None and v != ""})
    req = urllib.request.Request(f"{BASE}{path}?{qs}", headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


TOOLS = [
    {
        "name": "search_telegram",
        "description": "Search 3.35M+ Telegram channels, groups, and public posts via DianSou with AI authenticity badges.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search keyword in any language (Chinese, English, Russian, Japanese, Korean, etc.)"},
                "kind": {"type": "string", "enum": ["all", "channel", "group"], "default": "all"},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "default": 10},
            },
            "required": ["query"],
        },
    },
    {
        "name": "check_telegram_channel",
        "description": "Audit a Telegram channel or group username for authenticity score (0-100), fake-subscriber signals, engagement ratio, 30-day growth, and scam/phishing risk.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "username": {"type": "string", "description": "Telegram @username or t.me/username link"},
            },
            "required": ["username"],
        },
    },
]


def _reply(msg_id, result=None, error=None):
    payload = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        payload["error"] = error
    else:
        payload["result"] = result
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main():
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        try:
            req = json.loads(raw)
        except json.JSONDecodeError:
            continue
        mid = req.get("id")
        method = req.get("method")
        if method == "initialize":
            _reply(mid, {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "diansou-mcp", "version": "1.0.0"},
            })
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            _reply(mid, {"tools": TOOLS})
        elif method == "tools/call":
            params = req.get("params") or {}
            name = params.get("name")
            args = params.get("arguments") or {}
            try:
                if name == "search_telegram":
                    data = _get("/search", {"q": args.get("query", ""), "kind": args.get("kind", "all"), "limit": args.get("limit", 10)})
                elif name == "check_telegram_channel":
                    data = _get("/check", {"u": args.get("username", "")})
                else:
                    _reply(mid, error={"code": -32601, "message": f"Unknown tool: {name}"})
                    continue
                _reply(mid, {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False, indent=2)}]})
            except Exception as e:
                _reply(mid, {"content": [{"type": "text", "text": f"Error: {e}"}], "isError": True})
        elif mid is not None:
            _reply(mid, error={"code": -32601, "message": f"Method not found: {method}"})


if __name__ == "__main__":
    main()
