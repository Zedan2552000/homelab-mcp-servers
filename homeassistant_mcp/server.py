import os
import httpx
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

HA_URL = os.getenv("HA_URL", "http://homeassistant.local:8123")
HA_TOKEN = os.getenv("HA_TOKEN")

if not HA_TOKEN:
    raise ValueError("HA_TOKEN is missing. Please add it to the .env file.")

# Initialize FastMCP Server
mcp = FastMCP("HomeAssistant")

def get_headers():
    return {
        "Authorization": f"Bearer {HA_TOKEN}",
        "Content-Type": "application/json"
    }

@mcp.tool()
async def get_entity_state(entity_id: str) -> str:
    """Get the current state and attributes of a Home Assistant entity."""
    url = f"{HA_URL}/api/states/{entity_id}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers())
        if response.status_code == 200:
            return response.text
        return f"Error: {response.status_code} - {response.text}"

@mcp.tool()
async def call_ha_service(domain: str, service: str, service_data: dict) -> str:
    """Call a Home Assistant service. (e.g. domain='light', service='turn_on', service_data={'entity_id': 'light.living_room'})"""
    url = f"{HA_URL}/api/services/{domain}/{service}"
    async with httpx.AsyncClient() as client:
        response = await client.post(url, headers=get_headers(), json=service_data)
        if response.status_code == 200:
            return f"Service {domain}.{service} called successfully. Response: {response.text}"
        return f"Error: {response.status_code} - {response.text}"

if __name__ == "__main__":
    mcp.run()
