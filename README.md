# Homelab & Local Stack MCP Servers (`FastMCP`)

Collection of four lightweight, MIT-licensed Model Context Protocol (MCP) servers for controlling local infrastructure from Claude Code, Claude Desktop, or any MCP client.

| Server | Directory | Capabilities |
|---|---|---|
| **Home Assistant MCP** | `homeassistant_mcp/server.py` | Query states, toggle entities, and call Home Assistant REST services via env-configured `HA_URL` & `HA_TOKEN`. |
| **OBS Studio MCP** | `obs_mcp/server.py` | Check OBS WebSocket status, list scenes, start/stop recordings via `obsws-python`. |
| **Ollama Local LLM MCP** | `ollama_mcp/server.py` | Enumerate pulled local models and generate completions on `http://localhost:11434`. |
| **Docker System MCP** | `system_mcp/server.py` | List containers and start/stop local Docker services safely via Docker CLI. |

## Quick Setup

```bash
pip install -r requirements.txt
cp homeassistant_mcp/.env.example homeassistant_mcp/.env
# Fill HA_URL and HA_TOKEN inside .env before starting homeassistant_mcp/server.py
```

## License
[MIT](LICENSE) — Copyright (c) 2026 Mohamed Ahmed Zedan
