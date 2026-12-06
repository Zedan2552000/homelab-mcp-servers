import sys
import traceback
from mcp.server.fastmcp import FastMCP
import obsws_python as obs

mcp = FastMCP("OBS-MCP")

def get_obs_client():
    try:
        # Default port 4455, assumes no password. If a password is required, 
        # it needs to be configured in OBS WebSocket settings.
        return obs.ReqClient(host='localhost', port=4455, password='')
    except Exception as e:
        return None, str(e)

@mcp.tool()
def obs_status() -> str:
    """Check if OBS Studio is running and websocket is accessible."""
    client, err = get_obs_client()
    if client:
        version = client.get_version().obs_version
        client.disconnect()
        return f"OBS Studio (v{version}) is accessible via Websocket."
    return f"Failed to connect to OBS: {err}"

@mcp.tool()
def obs_start_recording() -> str:
    """Start recording in OBS Studio."""
    client, err = get_obs_client()
    if not client:
        return f"Error: {err}"
    try:
        client.start_record()
        client.disconnect()
        return "Recording started."
    except Exception as e:
        return f"Failed to start recording: {e}"

@mcp.tool()
def obs_stop_recording() -> str:
    """Stop recording in OBS Studio."""
    client, err = get_obs_client()
    if not client:
        return f"Error: {err}"
    try:
        client.stop_record()
        client.disconnect()
        return "Recording stopped."
    except Exception as e:
        return f"Failed to stop recording: {e}"

@mcp.tool()
def obs_get_scenes() -> str:
    """Get a list of all scene names in OBS."""
    client, err = get_obs_client()
    if not client:
        return f"Error: {err}"
    try:
        resp = client.get_scene_list()
        scenes = [s['sceneName'] for s in resp.scenes]
        client.disconnect()
        return f"Scenes: {', '.join(scenes)}"
    except Exception as e:
        return f"Failed to get scenes: {e}"

if __name__ == "__main__":
    mcp.run()
