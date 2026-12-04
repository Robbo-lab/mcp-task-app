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

Call direct HTTP route (JSON body) -- Pick one, depending on if #Auth is required
```bash
MILES=
curl -s -X POST "$BASE/convert-miles-to-kilometers" -H "Content-Type: application/json" -H $AUTH -d "{\"miles\": $MILES}"
curl -s -X POST "$BASE/convert-miles-to-kilometers" -H "Content-Type: application/json"  -d "{\"miles\": $MILES}"
```
> [Troubleshooting](mcp_curl_test_examples.md#5-optional-plain-http-endpoint-checks)

## Tools

List available tools
```bash
mcp tools/list | python -c 'import sys,json; payload=sys.stdin.read(); tools=json.loads(payload)["result"]["tools"]; [(print(t["name"]), [print("  "+k+" ("+v.get("type","unknown")+(", required" if k in t.get("inputSchema",{}).get("required",[]) else ", optional")+")") for k,v in t.get("inputSchema",{}).get("properties",{}).items()]) for t in tools]'
```

Call a tool
```bash
#Set your Tool & Args individually then run
TOOL=""
ARGS='{"":}'

mcp tools/call "\"name\":\"$TOOL\",\"arguments\":$ARGS" "$TOOL"
```
> [Troubleshooting](mcp_curl_test_examples.md#2-list-and-call-tools)

## Resources

```bash
# List available resources
mcp resources/list | python -c 'import sys,json; data=sys.stdin.read(); [print(r["name"]+": "+r["uri"]) for r in json.loads(data)["result"]["resources"]]'
```

Read a resource
```bash
#Set URI then run
URI=""

mcp resources/read "\"uri\":\"$URI\"" "$URI"
```
> [Troubleshooting](mcp_curl_test_examples.md#3-resources)

## Prompts

```bash
# List available prompts
mcp prompts/list | python -c 'import sys,json; prompts=json.loads(sys.stdin.read().strip())["result"]["prompts"]; [(print(p["name"]), [print("  "+a["name"]+(" (required)" if a.get("required") else " (optional)")) for a in p.get("arguments",[])]) for p in prompts]'
```

Get a prompt with arguments
> Both the key and the value are strings.
```bash
#Set prompt and args
PROMPT=""
ARGS='{"":"",}'

mcp prompts/get "\"name\":\"$PROMPT\",\"arguments\":$ARGS" "$PROMPT"
```
> [Troubleshooting](mcp_curl_test_examples.md#4-prompts)