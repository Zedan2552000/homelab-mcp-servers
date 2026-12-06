import sys
import traceback
import json
import urllib.request
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Ollama-MCP")
OLLAMA_URL = "http://localhost:11434"

@mcp.tool()
def ollama_list_models() -> str:
    """List all available models in the local Ollama instance."""
    try:
        req = urllib.request.Request(f"{OLLAMA_URL}/api/tags")
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read())
            models = [m['name'] for m in data.get('models', [])]
            return f"Installed Local Models:\n" + "\n".join(models)
    except Exception as e:
        return f"Failed to connect to Ollama (Is it running?): {str(e)}"

@mcp.tool()
def ollama_generate(model: str, prompt: str) -> str:
    """Send a prompt to a local Ollama model and get a response."""
    try:
        data = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode('utf-8')
        req = urllib.request.Request(f"{OLLAMA_URL}/api/generate", data=data, headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read())
            return result.get('response', '')
    except Exception as e:
        return f"Failed to generate response: {str(e)}"

if __name__ == "__main__":
    mcp.run()
