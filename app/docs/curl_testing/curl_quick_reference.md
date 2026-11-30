# Curl Testing Quick Reference

> For detailed test scenarios and expected outputs see: [curl test examples](mcp_curl_test_examples.md)

Copy and paste the Setup variables once per session.
Then copy and paste the commands as you need.

Contents:
[Setup](#setup)
[Health & HTTP API](curl_quick_reference.md#health--http-api)
[MCP Handshake](curl_quick_reference.md#mcp-handshake)
[Tools](curl_quick_reference.md#tools)
[Resources](curl_quick_reference.md#resources)
[Prompts](curl_quick_reference.md#prompts)

## Setup

```bash
BASE="http://localhost:8003"
MCP="\$BASE/mcp/"
ACCEPT="Accept: application/json, text/event-stream"
PROTO="MCP-Protocol-Version: 2025-06-18"
AUTH="Authorization: Bearer 143f4a46d74fee0d7918b2857577868cb3daf9e6e50ee91c2f7975ba26fdb8f7"

SESSION=(curl -sD - -o /dev/null "MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -d '{"jsonrpc":"2.0","id":0,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}' \
  | awk 'BEGIN{IGNORECASE=1} /^mcp-session-id:/ {sub\((/\r\)\$/,""); print \$2}')

echo "SESSION=\$SESSION"
```
[Troubleshooting](mcp_curl_test_examples.md#quick-connectivity--session-capture-run-this-first)

## Health & HTTP API

```bash
# Check server health
curl -s "\$BASE/health"

# Call direct HTTP route (JSON body)
curl -s -X POST "\$BASE/miles-to-kilometers" \
  -H "Content-Type: application/json" \
  -H "\$AUTH" \
  -d '{"miles": 3.1}'

# Call direct HTTP route (query parameter)
curl -s -X POST "\$BASE/miles-to-km?distance=25" -H "\$AUTH"
```
[Troubleshooting](mcp_curl_test_examples.md#5-optional-plain-http-endpoint-checks)

## MCP Handshake

```bash
curl -s "$MCP" -H "Content-Type: application/json" \
-H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" \
-d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{"roots":{"listChanged":true}},"clientInfo":{"name":"curl","version":"1.0"}}}'
```
[Troubleshooting](mcp_curl_test_examples.md#1-mcp-handshake)

## Tools

```bash
# List available tools
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'

# Call a tool
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"miles_to_kilometers_miles_to_kilometers_post","arguments":{"miles":3.1}}}'
```
[Troubleshooting](mcp_curl_test_examples.md#2-list-and-call-tools)

## Resources

```bash
# List available resources
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":4,"method":"resources/list","params":{}}'

# Read a resource
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":5,"method":"resources/read","params":{"uri":"resource://unit_reference"}}'
```
[Troubleshooting](mcp_curl_test_examples.md#3-resources)

## Prompts

```bash
# List available prompts
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":6,"method":"prompts/list","params":{}}'

# Get a prompt with arguments
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":7,"method":"prompts/get","params":{"name":"explain_conversion","arguments":{"input_value":"100","input_unit":"celsius","target_unit":"fahrenheit"}}}'
```

[Troubleshooting](mcp_curl_test_examples.md#4-prompts)