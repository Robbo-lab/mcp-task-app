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
BASE="http://localhost:8003"
MCP="$BASE/mcp/"
SSE="$BASE/sse/"
AUTH="Authorization: Bearer 143f4a46d74fee0d7918b2857577868cb3daf9e6e50ee91c2f7975ba26fdb8f7"
ACCEPT="Accept: application/json, text/event-stream"
PROTO="MCP-Protocol-Version: 2025-06-18"
SESSION=$(curl -sD - -o /dev/null "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -d '{"jsonrpc":"2.0","id":0,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}' \
  | awk 'BEGIN{IGNORECASE=1} /^mcp-session-id:/ {sub(/\r$/,""); print $2}')
echo $SESSION
```

> [Troubleshooting](mcp_curl_test_examples.md#quick-connectivity--session-capture-run-this-first)

## Health & HTTP API

```bash
# Check server health
curl -s "$BASE/health"
```

Call direct HTTP route (JSON body) -- Pick one, depending on if #Auth is required
```bash
curl -s -X POST "$BASE/miles-to-kilometers" -H "Content-Type: application/json" -d '{"miles": 3.1}'
curl -s -X POST "$BASE/miles-to-kilometers" -H "Content-Type: application/json" -H $AUTH -d '{"miles": 3.1}'
```

Call direct HTTP route (query parameter) -- Pick one, depending on if #Auth is required 
```bash
curl -s -X POST "$BASE/miles-to-km?distance=25" -H $AUTH
curl -s -X POST "$BASE/miles-to-km?distance=25"
```
> [Troubleshooting](mcp_curl_test_examples.md#5-optional-plain-http-endpoint-checks)

## Tools

List available tools
```bash
curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
| python -c 'import sys,json; payload=sys.stdin.read().split("data: ",1)[1].strip(); tools=json.loads(payload)["result"]["tools"]; [(print(t["name"]), [print("  "+k+" ("+v.get("type","unknown")+(", required" if k in t.get("inputSchema",{}).get("required",[]) else ", optional")+")") for k,v in t.get("inputSchema",{}).get("properties",{}).items()]) for t in tools]'
```

Call a tool
```bash
#Set your Tool & Args individually then run
TOOL=""
ARGS'{"":}'

curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"tools/call\",\"params\":{\"name\":\"$TOOL\",\"arguments\":$ARGS}}"
```
> [Troubleshooting](mcp_curl_test_examples.md#2-list-and-call-tools)

## Resources

```bash
# List available resources
curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d '{"jsonrpc":"2.0","id":4,"method":"resources/list","params":{}}' \
 | python -c 'import sys,json; data=sys.stdin.read().split("data: ",1)[1].strip(); [print(r["name"]+": "+r["uri"]) for r in json.loads(data)["result"]["resources"]]'
```

Read a resource
```bash
#Set URI then run
URI=""

curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d "{\"jsonrpc\":\"2.0\",\"id\":5,\"method\":\"resources/read\",\"params\":{\"uri\":\"$URI\"}}"
```
> [Troubleshooting](mcp_curl_test_examples.md#3-resources)

## Prompts

```bash
# List available prompts
curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d '{"jsonrpc":"2.0","id":6,"method":"prompts/list","params":{}}' \
| python -c 'import sys,json; prompts=json.loads(sys.stdin.read().split("data: ",1)[1].strip())["result"]["prompts"]; [(print(p["name"]), [print("  "+a["name"]+(" (required)" if a.get("required") else " (optional)")) for a in p.get("arguments",[])]) for p in prompts]'
```

Get a prompt with arguments
> Both the key and the value are strings.
```bash
#Set prompt and args
PROMPT=""
ARGS="{}"

curl -s "$MCP" -H "Content-Type: application/json" -H "$ACCEPT" -H "$PROTO" -H "Mcp-Session-Id: $SESSION" -d "{\"jsonrpc\":\"2.0\",\"id\":7,\"method\":\"prompts/get\",\"params\":{\"name\":\"\($PROMPT\",\"arguments\":\)$ARGS}}"
```

> [Troubleshooting](mcp_curl_test_examples.md#4-prompts)