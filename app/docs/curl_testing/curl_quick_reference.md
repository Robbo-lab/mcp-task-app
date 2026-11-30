# Curl Testing Quick Reference

> For detailed test scenarios and expected outputs see: [curl test examples](mcp_curl_test_examples.md)

Copy and paste the Setup variables once per session.
Then copy and paste the commands as you need.

Contents:  
[Setup](#setup)  
[Health & HTTP API](#health--http-api) 
[Tools](#tools)  
[Resources](#resources)  
[Prompts](#prompts)  

## Setup

Start the server:

```bash
python main.py
```

In a second terminal, copy and run to start the session:

```bash
BASE=${BASE:-http://localhost:8003}
MCP=${MCP:-$BASE/mcp/}
AUTH="Authorization: Bearer 143f4a46d74fee0d7918b2857577868cb3daf9e6e50ee91c2f7975ba26fdb8f7"
ACCEPT="Accept: application/json, text/event-stream"
PROTO="MCP-Protocol-Version: 2026-07-28"
mcp() {
  local method="$1" args="${2:-}" name="${3:-}"
  local meta='"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0"}}'
  local params="{${args:+$args,}$meta}"
  local -a headers=(-H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Method: $method")
  [ -n "$name" ] && headers+=(-H "Mcp-Name: $name")
  curl -s "$MCP" "${headers[@]}" \
    -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"$method\",\"params\":$params}"
}
echo "complete"
```

> [Troubleshooting](mcp_curl_test_examples.md#setup-run-this-first)

## Health & HTTP API

Check server health
```bash
curl -s "$BASE/health"
```

Discover the server: supported versions, capabilities, server info
```bash
mcp server/discover
```
[Troubleshooting](mcp_curl_test_examples.md#1-mcp-handshake)

## Tools

List available tools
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
> [Troubleshooting](mcp_curl_test_examples.md#2-list-and-call-tools)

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
> [Troubleshooting](mcp_curl_test_examples.md#3-resources)

## Prompts

```bash
# List available prompts
curl -s "\$MCP" \
  -H "Content-Type: application/json" \
  -H "\$ACCEPT" \
  -H "\$PROTO" \
  -H "Mcp-Session-Id: \$SESSION" \
  -d '{"jsonrpc":"2.0","id":6,"method":"prompts/list","params":{}}'

Get a prompt with arguments
> Both the key and the value are strings.
```bash
#Set prompt and args
PROMPT=""
ARGS="{}"

curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d "{\"jsonrpc\":\"2.0\",\"id\":7,\"method\":\"prompts/get\",\"params\":{\"name\":\"\($PROMPT\",\"arguments\":\)$ARGS}}"
```

[Troubleshooting](mcp_curl_test_examples.md#4-prompts)