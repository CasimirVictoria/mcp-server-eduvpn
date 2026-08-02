# mcp-server-eduvpn 🌐🛡️

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-Model%20Context%20Protocol-blue.svg)](https://modelcontextprotocol.io/)

An open-source **Model Context Protocol (MCP) server** for controlling **EduVPN** and **NetworkManager** OpenVPN/WireGuard connections directly from AI agents (Google Antigravity, Claude Desktop, Cursor).

---

## ✨ Features

- **🟢 Connection Monitoring:** Real-time query of active NetworkManager VPN interfaces.
- **🔌 Connect & Disconnect:** Programmatically trigger VPN profile activation or tear-down.
- **🔄 Auto-Renewal Integration:** Optional tool execution for automated 7-day 2FA web portal profile renewal.

---

## 🛠️ Tools

| Tool | Parameters | Description |
| :--- | :--- | :--- |
| `vpn_status` | *None* | Queries NetworkManager to check if the EduVPN connection is active. |
| `vpn_connect` | *None* | Activates the `eduVPN` profile via NetworkManager (`nmcli con up`). |
| `vpn_disconnect` | *None* | Deactivates the `eduVPN` profile via NetworkManager (`nmcli con down`). |
| `vpn_renew` | *None* | Triggers the automated 7-day EduVPN profile renewal script. |

---

## ⚙️ MCP Configuration

Add to your `mcp_config.json`:

```json
{
  "mcpServers": {
    "eduvpn": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "/path/to/mcp-server-eduvpn",
        "server.py"
      ],
      "env": {
        "VPN_CONNECTION_NAME": "eduVPN"
      }
    }
  }
}
```

---

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.
