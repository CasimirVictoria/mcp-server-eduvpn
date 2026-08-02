#!/usr/bin/env python3
"""
MCP Server for EduVPN & NetworkManager Control
Provides tools to query VPN status, connect, disconnect, and trigger profile renewals.
"""

import asyncio
import json
import os
import subprocess
import logging
from typing import List, Dict, Any
from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
import mcp.types as types

VPN_CONNECTION_NAME = os.environ.get("VPN_CONNECTION_NAME", "eduVPN")
AUTO_RENEW_SCRIPT = os.environ.get("AUTO_RENEW_SCRIPT", "/home/casimir/Documents/Segon_Cervell/TFM/MCP_Academic_Spain/auto_renew_uv_vpn.py")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mcp-server-eduvpn")

server = Server("mcp-server-eduvpn")

async def vpn_is_active() -> bool:
    """Checks if the VPN connection is currently active in NetworkManager."""
    try:
        proc = await asyncio.create_subprocess_exec(
            "nmcli", "connection", "show", "--active",
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        stdout, _ = await proc.communicate()
        return VPN_CONNECTION_NAME.lower() in stdout.decode().lower()
    except Exception:
        return False

async def vpn_connect() -> Dict[str, Any]:
    """Connects the EduVPN profile via NetworkManager."""
    try:
        proc = await asyncio.create_subprocess_exec(
            "nmcli", "con", "up", VPN_CONNECTION_NAME,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=30)
        success = proc.returncode == 0
        return {
            "connected": success,
            "message": stdout.decode().strip() or stderr.decode().strip()
        }
    except asyncio.TimeoutError:
        return {"connected": False, "message": "Timeout: VPN connection attempt timed out"}
    except Exception as e:
        return {"connected": False, "message": str(e)}

async def vpn_disconnect() -> Dict[str, Any]:
    """Disconnects the EduVPN profile via NetworkManager."""
    try:
        proc = await asyncio.create_subprocess_exec(
            "nmcli", "con", "down", VPN_CONNECTION_NAME,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await proc.communicate()
        success = proc.returncode == 0
        return {
            "disconnected": success,
            "message": stdout.decode().strip() or stderr.decode().strip()
        }
    except Exception as e:
        return {"disconnected": False, "message": str(e)}

@server.list_tools()
async def handle_list_tools() -> List[types.Tool]:
    return [
        types.Tool(
            name="vpn_status",
            description="Checks the current status of the EduVPN connection.",
            inputSchema={"type": "object", "properties": {}}
        ),
        types.Tool(
            name="vpn_connect",
            description="Connects to the EduVPN network via NetworkManager.",
            inputSchema={"type": "object", "properties": {}}
        ),
        types.Tool(
            name="vpn_disconnect",
            description="Disconnects from the EduVPN network.",
            inputSchema={"type": "object", "properties": {}}
        ),
        types.Tool(
            name="vpn_renew",
            description="Triggers the automated 7-day EduVPN profile renewal process.",
            inputSchema={"type": "object", "properties": {}}
        )
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[types.TextContent]:
    try:
        if name == "vpn_status":
            active = await vpn_is_active()
            res = {
                "vpn": VPN_CONNECTION_NAME,
                "active": active,
                "status": f"🟢 Connected — institutional access active" if active else "🔴 Disconnected — open access only"
            }
            return [types.TextContent(type="text", text=json.dumps(res, indent=2))]

        elif name == "vpn_connect":
            res = await vpn_connect()
            return [types.TextContent(type="text", text=json.dumps(res, indent=2))]

        elif name == "vpn_disconnect":
            res = await vpn_disconnect()
            return [types.TextContent(type="text", text=json.dumps(res, indent=2))]

        elif name == "vpn_renew":
            if os.path.exists(AUTO_RENEW_SCRIPT):
                proc = await asyncio.create_subprocess_exec(
                    "python3", AUTO_RENEW_SCRIPT,
                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
                )
                stdout, stderr = await proc.communicate()
                res = {
                    "success": proc.returncode == 0,
                    "output": stdout.decode().strip() or stderr.decode().strip()
                }
            else:
                res = {"success": False, "error": f"Auto-renew script not found at {AUTO_RENEW_SCRIPT}"}
            return [types.TextContent(type="text", text=json.dumps(res, indent=2))]

    except Exception as e:
        return [types.TextContent(type="text", text=f"Exception: {str(e)}")]

    return [types.TextContent(type="text", text=f"Unknown tool: {name}")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, InitializationOptions(
            server_name="mcp-server-eduvpn", server_version="1.0.0",
            capabilities=server.get_capabilities(notification_options=NotificationOptions(), experimental_capabilities={})
        ))

if __name__ == "__main__":
    asyncio.run(main())
