"""Shared helpers for the Raid video pipeline (scout -> watch -> feasibility)."""
import json
import os
import pathlib
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PIPE = ROOT / "pipeline"
CONFIG = json.loads((PIPE / "config.json").read_text())

# Keys are injected by the environment's network proxy (Network secrets, header x-goog-api-key).
# A local env var wins if set; otherwise a placeholder is sent and the proxy replaces it.
PLACEHOLDER = "injected-by-proxy"


def google_key(var):
    return os.environ.get(var) or PLACEHOLDER


def http_json(url, key_var, body=None, timeout=300):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={"x-goog-api-key": google_key(key_var), "Content-Type": "application/json"},
        method="POST" if data else "GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf8", "ignore")[:500]
        raise RuntimeError(f"HTTP {e.code} from {url.split('?')[0]}: {detail}") from None


def run_dir(date):
    d = PIPE / "runs" / date
    d.mkdir(parents=True, exist_ok=True)
    return d
