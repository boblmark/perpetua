#!/usr/bin/env python3
"""Parallel.ai web API client (DRAFT, 2026-12-06).

Wires Parallel Search / Extract into Perpetua once the API key lands.
Status: account registered (Google cgb479023@gmail.com), Default API Key
auto-created, $20 free credit on the live account. The key value is NOT
in this file and NOT in any file yet -- the user copies it from the
Parallel API Keys page into Dash's secure form; Dash then puts it in
the vault. This client reads it only from the PARALLEL_API_KEY env var.

Verified against official docs (docs.parallel.ai, crawled 2026-12-06):
- Base https://api.parallel.ai; auth header `x-api-key: <key>`.
- POST /v1/search and /v1/extract are the GA paths for new integrations.
- /v1/search REQUIRES `search_queries` (at least one short keyword
  query). `max_results`, `source_policy`, `fetch_policy` go inside
  `advanced_settings`; top-level copies return 422. Sending only
  `objective` also returns 422.
- /v1/extract: `full_content`, `fetch_policy`, `excerpt_settings` go
  inside `advanced_settings`; top-level copies return 422.
- Pricing (docs, 2026-12-03): Search turbo/fast $1/1k requests,
  basic/advanced $5/1k; Extract $1/1k URLs; Task lite $5/1k runs.
  Default rate limits: 600/min Search/Extract.

Candidate plug-in points (not wired yet -- needs the key + a user nod
on which leg goes first):
1. trend_spike_detector.py (/home/hatch/data/trend_spike_detector.py):
   today it reads Google Trends RSS + Google News RSS + YouTube
   trending API. Parallel Search (mode=fast) can replace the two RSS
   legs, which are the brittle ones, and return LLM-ready excerpts.
2. competitor_weekly_collect.py: Parallel Extract can pull competitor
   pages to markdown without spending a browser slot.
3. Daily-evolution council pre-research: Task API, processor=lite,
   for a cited research brief before the browser brains run.

Usage:
  PARALLEL_API_KEY=... python3 parallel_client.py --smoke-test
  PARALLEL_API_KEY=... python3 parallel_client.py search \
      --objective "viral AI chatbot news today" --query "AI chatbot viral"
  PARALLEL_API_KEY=... python3 parallel_client.py extract \
      --url https://example.com/article --objective "key claims"
"""
import json
import os
import sys
import urllib.request
import urllib.error

BASE = "https://api.parallel.ai"
TIMEOUT = 30


def _key():
    key = os.environ.get("PARALLEL_API_KEY", "").strip()
    if not key:
        print("PARALLEL_API_KEY is not set. The key lives in the vault; "
              "export it for this call only, never write it to a file.",
              file=sys.stderr)
        sys.exit(2)
    return key


def _post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"x-api-key": _key(), "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:500]
        return e.code, {"error": body}


def search(objective, queries, mode="fast", max_results=10):
    """One Search call. queries: list of short keyword strings (required)."""
    payload = {
        "objective": objective,
        "search_queries": queries,
        "mode": mode,
        "advanced_settings": {"max_results": max_results},
    }
    return _post("/v1/search", payload)


def extract(urls, objective=None):
    """One Extract call. urls: list of URLs."""
    payload = {"urls": urls}
    if objective:
        payload["objective"] = objective
    return _post("/v1/extract", payload)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd == "--smoke-test":
        # Cheapest real call: one turbo Search, 5 results.
        status, body = search(
            "Is Parallel Search API reachable?",
            ["Parallel AI search API"],
            mode="turbo", max_results=5,
        )
        print(json.dumps({"http_status": status,
                          "keys": sorted(body.keys())}, ensure_ascii=False))
        return 0 if status == 200 else 1
    if cmd == "search":
        import argparse
        p = argparse.ArgumentParser()
        p.add_argument("--objective", required=True)
        p.add_argument("--query", required=True, action="append")
        p.add_argument("--mode", default="fast")
        p.add_argument("--max-results", type=int, default=10)
        a = p.parse_args(argv[1:])
        status, body = search(a.objective, a.query, a.mode, a.max_results)
        print(json.dumps({"http_status": status, "body": body},
                         ensure_ascii=False, indent=2)[:8000])
        return 0 if status == 200 else 1
    if cmd == "extract":
        import argparse
        p = argparse.ArgumentParser()
        p.add_argument("--url", required=True, action="append")
        p.add_argument("--objective", default=None)
        a = p.parse_args(argv[1:])
        status, body = extract(a.url, a.objective)
        print(json.dumps({"http_status": status, "body": body},
                         ensure_ascii=False, indent=2)[:8000])
        return 0 if status == 200 else 1
    print("unknown command: %s" % cmd, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
