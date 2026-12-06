import sys
import traceback
import subprocess
import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("System-MCP")

@mcp.tool()
def docker_list_containers() -> str:
    """List all Docker containers (running and stopped)."""
    try:
        # Run docker ps -a --format json
        result = subprocess.run(
            ['docker', 'ps', '-a', '--format', '{{json .}}'],
            capture_output=True, text=True, check=True
        )
        # format output
        containers = []
        for line in result.stdout.strip().split('\n'):
            if line:
                try:
                    c = json.loads(line)
                    containers.append(f"[{c.get('State', 'unknown')}] {c.get('Names', 'unnamed')} (ID: {c.get('ID', '')}) - {c.get('Image', '')}")
                except json.JSONDecodeError:
                    containers.append(line)
        if not containers:
            return "No Docker containers found."
        return "Docker Containers:\n" + "\n".join(containers)
    except subprocess.CalledProcessError as e:
        return f"Docker command failed: {e.stderr}"
    except Exception as e:
        return f"Error executing docker: {e}"

@mcp.tool()
def docker_start_container(container_name_or_id: str) -> str:
    """Start a specific Docker container."""
    try:
        result = subprocess.run(['docker', 'start', container_name_or_id], capture_output=True, text=True, check=True)
        return f"Container started: {result.stdout.strip()}"
    except subprocess.CalledProcessError as e:
        return f"Failed to start container: {e.stderr}"

@mcp.tool()
def docker_stop_container(container_name_or_id: str) -> str:
    """Stop a specific Docker container."""
    try:
        result = subprocess.run(['docker', 'stop', container_name_or_id], capture_output=True, text=True, check=True)
        return f"Container stopped: {result.stdout.strip()}"
    except subprocess.CalledProcessError as e:
        return f"Failed to stop container: {e.stderr}"

if __name__ == "__main__":
    mcp.run()
