#!/usr/bin/env python3
import subprocess
import json
import os

env = os.environ.copy()
env['APPLE_KEY_ID'] = 'test_key_id'
env['APPLE_ISSUER_ID'] = 'test_issuer_id'
env['APPLE_PRIVATE_KEY'] = 'test_private_key'
env['APPLE_BUNDLE_ID'] = 'com.test.app'

# Start the server
proc = subprocess.Popen(
    ['node', 'dist/index.js'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    env=env,
    text=True
)

# Send initialize request
init_request = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {
            "name": "test",
            "version": "1.0"
        }
    }
}

proc.stdin.write(json.dumps(init_request) + '\n')
proc.stdin.flush()

# Read response
line = proc.stdout.readline()
print("Initialize response:", line)

# Send initialized notification
init_notification = {
    "jsonrpc": "2.0",
    "method": "notifications/initialized"
}

proc.stdin.write(json.dumps(init_notification) + '\n')
proc.stdin.flush()

# Send list tools request
list_tools_request = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}

proc.stdin.write(json.dumps(list_tools_request) + '\n')
proc.stdin.flush()

# Read response
line = proc.stdout.readline()
print("List tools response:", line)

# Parse and display tools
try:
    response = json.loads(line)
    tools = response.get('result', {}).get('tools', [])
    print(f"\nFound {len(tools)} tools:")
    for tool in tools:
        print(f"  - {tool['name']}: {tool['description']}")
except Exception as e:
    print("Error parsing response:", e)

proc.terminate()
proc.wait()
