"""Fetch a URL once and keep the bytes.

A failed fetch raises FetchError with the reason. The caller records it on the card, so a document
that could not be fetched is never mistaken for a document that does not exist. What was fetched
stays in cache/http, with the time of the fetch. Delete that folder to fetch again.
"""
import hashlib
import json
import os
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "cache", "http")
AGENT = "modelcards/0.1 (model documentation research)"
_last = {}


class FetchError(RuntimeError):
    pass


def _open(url, pause):
    """Read a URL, at most one request per `pause` seconds to the same host. Returns (bytes, Link header)."""
    host = url.split("/")[2]
    time.sleep(max(0.0, _last.get(host, 0) + pause - time.time()))
    _last[host] = time.time()
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read(), response.headers.get("Link") or ""


def _path(url):
    os.makedirs(CACHE, exist_ok=True)
    return os.path.join(CACHE, hashlib.sha256(url.encode()).hexdigest())


def get(url, pause=0.0):
    path = _path(url)
    if os.path.exists(path):
        return open(path, "rb").read()
    error = None
    for wait in (0, 5, 30):
        time.sleep(wait)
        try:
            data, _ = _open(url, pause)
        except urllib.error.HTTPError as e:
            error = "HTTP %s" % e.code
            if e.code not in (408, 429, 500, 502, 503, 504):
                break
            continue
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            error = "%s: %s" % (type(e).__name__, e)
            continue
        with open(path, "wb") as f:
            f.write(data)
        with open(path + ".json", "w") as f:
            json.dump({"url": url, "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "bytes": len(data)}, f)
        return data
    raise FetchError("%s (%s)" % (error, url))


def fetched_at(url):
    path = _path(url) + ".json"
    return json.load(open(path))["fetched_at"] if os.path.exists(path) else ""


def listing(url):
    """All entries of a paged Hub listing. The Hub gives the next page in a Link header."""
    path = _path("listing " + url)
    if os.path.exists(path):
        return json.load(open(path))
    entries, page = [], url
    while page:
        try:
            data, link = _open(page, 0.2)
            entries += json.loads(data)
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
            raise FetchError("%s: %s (%s)" % (type(e).__name__, e, page))
        page = link[link.index("<") + 1:link.index(">")] if 'rel="next"' in link else None
    with open(path, "w") as f:
        json.dump(entries, f)
    return entries
