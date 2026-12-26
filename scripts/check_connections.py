"""Exercise both cloud credentials without printing the key or a response body."""
import os
import json
from collect import mcp, fetch, GH

mcp("initialize",dict(protocolVersion="2025-11-25",capabilities={},clientInfo=dict(name="paper-list",version="1")))
tools = mcp("tools/list", {})["tools"]
assert any(tool["name"] == "get_paper_code" for tool in tools)
result = mcp("tools/call",dict(name="get_paper_code",arguments={"url":"https://arxiv.org/abs/2612.40532"}))
assert result.get("content"), "Missing answer from alphaXiv"
print("alphaXiv initialize + tools/list + get_paper_code succeeded")
reply = mcp("tools/call",dict(name="list_library",arguments={"include_papers":True}))
folders = json.loads(reply["content"][0]["text"])["folders"]
assert any(p.get("type")=="public" for f in folders for p in f.get("papers",[])), "No public bookmarks visible"
print("Authenticated bookmark read succeeded")
repo=json.loads(fetch(GH+"worldEngineDev/WEDex-Harness",os.environ["GH_TOKEN"]))
assert not repo["private"]
print("GitHub REST repository check succeeded")
