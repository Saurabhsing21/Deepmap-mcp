# Client Config Examples (DeepMap MCP)

## Before using these configs
1. Ensure dependencies are installed for this project environment.
2. Ensure the dataset exists at `DEEPMAP_MCP_DATASET_PATH`.
3. Validate tool list locally:

```bash
PYTHONPATH=/Users/apple/Projects/Agent4agent/deepmap-mcp/src python3 -m deepmap_mcp.cli --list-tools
```

## Files
- `claude_desktop_config.json`: sample block for Claude Desktop MCP config.
- `codex_mcp_config.json`: sample block for Codex MCP config.

If your client already has other servers configured, merge only the `deepmap-mcp` object under `mcpServers`.
