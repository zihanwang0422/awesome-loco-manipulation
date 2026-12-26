"""Record the official daily cs.RO roster, check each ID against Atom and enrich code candidates."""
import os, time, re, json, datetime as dt
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from xml.etree import ElementTree as ET
from bs4 import BeautifulSoup
from library import excluded

ALPHA = "https://api.alphaxiv.org/mcp/v1"
GH = "https://api.github.com/repos/"
ARXIV = "https://export.arxiv.org/api/query?id_list="
UA = "awesome-loco-manipulation/1.0 (+https://github.com/zihanwang0422/awesome-loco-manipulation)"
GITHUB = re.compile(r'https://github\.com/([\w.-]+/[\w.-]+)', re.I)


def fetch(url, token="", body=None):
    headers = {"User-Agent": UA}
    if token:
        headers["Authorization"] = "Bearer " + token
    if body:
        headers.update({"Content-Type":"application/json", "Accept":"application/json, text/event-stream"})
    req = Request(url, json.dumps(body).encode() if body else None, headers)
    for delay in [4, 12, 0]:
        try:
            with urlopen(req, timeout=30) as f:
                return f.read().decode()
        except Exception as e:
            if isinstance(e, ValueError) or not delay or isinstance(e, HTTPError) and e.code in (400,401,403,404):
                raise
            time.sleep(delay)


def mcp(method, params):
    key = os.environ["ALPHAXIV_API_KEY"].strip()
    key = re.sub(r"^(?:export\s+)?ALPHAXIV_API_KEY\s*=\s*", "", key, flags=re.I).strip("\"' ")
    key = re.sub(r"^(?:Authorization:\s*)?Bearer\s+", "", key, flags=re.I).strip()
    if not key or any(c.isspace() for c in key):
        raise ValueError("Check alphaXiv secret formatting")
    raw = fetch(ALPHA, key, dict(jsonrpc="2.0",id=1,method=method,params=params))
    for line in raw.splitlines():
        if line.startswith("data:") or line.startswith("{"):
            obj = json.loads(line.removeprefix("data:").strip())
            if obj.get("id") == 1:
                if "error" in obj or obj["result"].get("isError"):
                    raise ValueError("MCP tool error")
                return obj["result"]
    raise ValueError("Missing MCP response")


def listing(html):
    page = BeautifulSoup(html, "html.parser")
    date = dt.datetime.strptime(page.find("h3").get_text().split(", ")[1], "%d %B %Y").date().isoformat()
    total = int(re.search(r'Total of (\d+) entries',page.get_text())[1])
    rows, counts = {}, {}
    for head in page.select("h3"):
        match = re.match(r'(New|Cross|Replacement) submissions .*?of (\d+)',head.get_text())
        if match:
            counts[match[1]] = int(match[2])
    for item in page.select("dt"):
        aid = item.select_one('a[title="Abstract"]')["id"]
        meta = item.find_next_sibling("dd")
        kind = item.find_previous("h3").get_text().split()[0]
        title = " ".join(meta.select_one(".list-title").get_text().split())[6:].strip()
        urls = list(dict.fromkeys(a['href'] for a in meta.select('a.link-external[href^="https://"]')))
        rows[aid] = dict(kind=kind, title=title, links=urls)
    if len(rows) != total or sum(counts.values()) != total or not total or any(
        sum(r["kind"]==k for r in rows.values())!=v for k,v in counts.items()
    ):
        raise ValueError("Incomplete announcement list, retry before publishing")
    return dict(date=date,counts=counts,records=rows)


def filter_batch(batch):
    # Validate the full announcement upstream, then publish only eligible records.
    rows=batch["records"]
    removed={aid for aid,r in rows.items() if excluded(r["title"],aid)}
    if removed:
        batch.setdefault("source_counts",batch["counts"].copy())
        for aid in removed:
            batch["counts"][rows.pop(aid)["kind"]]-=1
        for field in ("missing_version","missing_alpha"):
            if field in batch:
                batch[field]=[aid for aid in batch[field] if aid in rows]


def collect():
    batch = listing(fetch("https://arxiv.org/list/cs.RO/new"))
    filter_batch(batch)
    rows = batch["records"]
    print(batch["date"], batch["counts"], flush=True)
    path = Path("batches", batch["date"]+".json")
    previous = json.loads(path.read_text())["records"] if path.exists() else {}
    if previous and previous.keys()!=rows.keys():
        raise ValueError("Changed batch IDs, review before replacing")
    ids = list(rows)
    for n in range(0,len(ids),50):
        time.sleep(3.2)
        try:
            xml = ET.fromstring(fetch(ARXIV + ",".join(ids[n:n+50]) + "&max_results=50"))
            for entry in xml.findall("{*}entry"):
                version = entry.findtext("{*}id").split("/")[-1]
                aid = version.split("v")[0]
                rows[aid]["version"] = version
                rows[aid]["first"] = entry.findtext("{*}published")[:10]
                rows[aid]["updated"] = entry.findtext("{*}updated")[:10]
        except Exception as error:
            print("::warning::Atom page",n,type(error).__name__)
    alpha = bool(os.getenv("ALPHAXIV_API_KEY"))
    if alpha:
        try:
            mcp("initialize",dict(protocolVersion="2025-11-25",capabilities={},clientInfo=dict(name="paper-list",version="1")))
        except Exception as e:
            print("::warning::alphaXiv initialization failed",type(e).__name__)
            alpha = False
    else:
        print("::warning::Missing ALPHAXIV_API_KEY. Only public metadata available.")
    for aid, row in rows.items():
        old = previous.get(aid,{})
        for key in ("first","updated","version","alpha"):
            if key in old:
                row.setdefault(key,old[key])
        if alpha and "alpha" not in row:
            try:
                result = mcp("tools/call", dict(name="get_paper_code",arguments=dict(url="https://arxiv.org/abs/"+aid)))
                row["alpha"] = sorted({"https://github.com/"+s.rstrip(".") for s in GITHUB.findall(json.dumps(result["content"]))})
            except Exception as e:
                print("::warning::alphaXiv",aid,type(e).__name__)
                if isinstance(e,HTTPError) and e.code in (401,403,429):
                    alpha = False
            time.sleep(1)
        repos = set(GITHUB.findall(" ".join(row["links"]+row.get("alpha",[]))))
        row["verified_repos"] = old.get("verified_repos",[])
        for repo in sorted(repos):
            try:
                info = json.loads(fetch(GH+repo,os.getenv("GH_TOKEN","")))
                if not info["private"] and info["html_url"] not in row["verified_repos"]:
                    row["verified_repos"].append(info["html_url"])
            except Exception as e:
                print("::warning::GitHub",repo,type(e).__name__)
    for key in ("version","alpha"):
        batch["missing_"+key] = [aid for aid,row in rows.items() if key not in row]
        print("missing", key,len(batch["missing_"+key]))
    print("public repositories",sum(len(r["verified_repos"]) for r in rows.values()))
    path.write_text(json.dumps(batch,ensure_ascii=False,indent=2)+"\n")
    if batch["missing_version"]:
        print("::warning::Missing Atom IDs, see batch for retry list")


if __name__ == "__main__":
    collect()
