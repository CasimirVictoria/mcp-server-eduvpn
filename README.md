# mcp-server-eduvpn 🌐🛡️

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-Model%20Context%20Protocol-blue.svg)](https://modelcontextprotocol.io/)

An open-source **Model Context Protocol (MCP) server** for controlling **EduVPN** and **NetworkManager** OpenVPN/WireGuard connections directly from AI agents (Google Antigravity, Claude Desktop, Cursor).

---

## 🏗️ Architecture & Ecosystem Integration

This server is part of a modular, sovereign **Academic Knowledge & AI Platform**:

```
                  ┌─────────────────────────────────────┐
                  │          AGY-Bridge / PWA           │
                  │   (Mobile Hub & Speech-to-Text)    │
                  └──────────────────┬──────────────────┘
                                     │
                  ┌──────────────────┴──────────────────┐
                  │    Google Antigravity AI Engine     │
                  └─┬─────────────────┬───────────────┬─┘
                    │                 │               │
  ┌─────────────────▼───┐  ┌──────────▼──────────┐  ┌─▼──────────────────┐
  │ mcp-server-academic │  │ mcp-server-eduvpn   │  │ mcp-server-jupyter │
  │ (Dialnet/CSIC/Open) │  │ (EduVPN / Network)  │  │ (SageMath/Python)  │
  └─────────────────────┘  └─────────────────────┘  └────────────────────┘
```

- **Integration with `mcp-server-academic-spain`:** Provides automated NetworkManager VPN tunnel activation (`eduVPN`) to enable subscription-restricted scientific searches and institutional PDF downloads.
- **Automated Profile Renewal:** Integrates with a headless Playwright daemon and local Maildir email parser to automate 7-day 2FA web portal profile renewals transparently in the background.
- **Integration with `agy-bridge`:** Allows remote VPN status monitoring and connection control from mobile devices over Tailscale WireGuard.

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
