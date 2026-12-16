"""Fetch what a card is built from, fresh in every run, and keep the bytes as they came.

    the Hub record            what Hugging Face holds about the repository, with its commit
    README.md, config.json    at that commit
    records of base models    only where a rule compares with them, and never of a model that is set aside
    EvalEval's registry       its models table and its manifest, at the commit of the registry dataset

A run asks for each address once and keeps the answer in its own folder. Nothing is taken from an
earlier run, so the commit, the gate and the counts on a card are those of the time it was built.

The one exception is asked for by name (Stored): a run that builds cards again from the sources an earlier
run kept, so that a change of the rules can be seen on the same documents. It takes the Hub record, config.json
and the README from that run and fetches none of them. The papers that a README names come as in every run:
from the cache of the old pipeline (cache/http), and from arXiv only if a PDF is not there.
"""
import hashlib
import http.client
import io
import json
import os
import re
import time
import urllib.error
import urllib.request

import pyarrow.parquet as pq

from . import web

HUB = "https://huggingface.co"
REGISTRY = "evaleval/entity-registry-data"
ABSENT = {401: "needs a login", 403: "needs a login", 404: "is not there"}


class NoRecord(RuntimeError):
    """Hugging Face does not give the record of a repository, so no card is written."""


class SetAside(RuntimeError):
    """The model is set aside until the reading instructions are frozen. Nothing about it is fetched."""


NOT_FETCHED = "not fetched, because the model is set aside until the reading instructions are frozen"
FETCHED_BY_MISTAKE = "fetched under an old name of a model that is set aside, and not used"


class Run:
    """One run of the program: its id, its cache folder, and every address it has asked for. set_aside holds
    the ids of the models that no run may fetch anything about, in any case of letters."""

    def __init__(self, out_root, set_aside=()):
        self.id = time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime())
        self.folder = os.path.join(out_root, "runs", self.id)
        self.seen = {}
        self.set_aside = {repo_id.lower() for repo_id in set_aside}

    def is_set_aside(self, repo_id):
        return str(repo_id or "").lower() in self.set_aside

    def start(self, repo_id):
        """The card of this model is built next (collect). A run that fetches has nothing to do for it."""

    def get(self, url):
        """One fetch: {'url', 'status', 'data', 'fetched_at'}. data is None when the server says that the
        address needs a login or is not there. Any other failure raises web.FetchError."""
        if url not in self.seen:
            self.seen[url] = self._fetch(url)
        return self.seen[url]

    def _fetch(self, url):
        error = None
        for wait in (0, 5, 30):
            time.sleep(wait + 0.1)
            got = {"url": url, "status": 200, "data": None}
            try:
                request = urllib.request.Request(url, headers={"User-Agent": web.AGENT})
                with urllib.request.urlopen(request, timeout=120) as response:
                    got["data"] = response.read()
            except urllib.error.HTTPError as e:
                error = "HTTP %s" % e.code
                if e.code in (408, 429, 500, 502, 503, 504):
                    continue
                if e.code not in ABSENT:
                    break
                got["status"] = e.code
            except (OSError, http.client.HTTPException) as e:
                error = "%s: %s" % (type(e).__name__, e)
                continue
            got["fetched_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            os.makedirs(self.folder, exist_ok=True)
            path = os.path.join(self.folder, hashlib.sha256(url.encode()).hexdigest())
            with open(path, "wb") as f:
                f.write(got["data"] or b"")
            with open(path + ".json", "w") as f:
                json.dump({k: v for k, v in got.items() if k != "data"}, f)
            return got
        raise web.FetchError("%s (%s)" % (error, url))


class Stored(Run):
    """A run that takes its documents from the card folders of an earlier run (their evidence.json and sources).
    An address the earlier run did not ask for is refused. Only EvalEval's registry is fetched, at the commit
    the earlier run used. requested lists the ids the earlier cards were asked for. A card is built from the
    documents of its own folder: several folders may hold the same address, such as the record of a base model,
    as it stood at different times, and then the folder of the card that is built counts (start)."""

    def __init__(self, out_root, stored_root, set_aside=()):
        super().__init__(out_root, set_aside=set_aside)
        self.stored_root, self.kept, self.requested, self.registry_commit = stored_root, {}, [], None
        self.own, self.mine = {}, {}                  # per id the documents of its folder, and those of the card that is built
        pinned = re.compile(re.escape("%s/datasets/%s/resolve/" % (HUB, REGISTRY)) + r"([0-9a-f]{40})/")
        for folder in sorted(os.listdir(stored_root)):
            path = os.path.join(stored_root, folder, "evidence.json")
            if not os.path.exists(path):
                continue
            evidence = json.load(open(path))
            self.requested.append(evidence["requested_as"])
            own = self.own.setdefault(evidence["requested_as"], {})
            for d in evidence["documents"]:
                own.setdefault(d["url"], (d, os.path.join(stored_root, folder, "sources", d["name"])))
                self.kept.setdefault(d["url"], own[d["url"]])
                commit = pinned.match(d["url"])
                if commit and self.registry_commit not in (None, commit.group(1)):
                    raise ValueError("the stored cards were built with more than one commit of the registry")
                self.registry_commit = commit.group(1) if commit else self.registry_commit

    def start(self, repo_id):
        self.mine = self.own.get(repo_id, {})

    def get(self, url):
        key = (url, self.mine[url][1]) if url in self.mine else url
        if key not in self.seen:
            self.seen[key] = self._fetch(url)
        return self.seen[key]

    def _fetch(self, url):
        entry, path = self.mine.get(url) or self.kept.get(url, (None, None))
        absent = re.search(r"\(HTTP (\d{3})\)$", entry["status"]) if entry else None
        if entry and entry["status"].startswith("fetched") and entry.get("in_sources"):
            data = open(path, "rb").read()
            if hashlib.sha256(data).hexdigest() != entry["sha256"]:
                raise web.FetchError("the stored file is not the one the earlier run fetched (%s)" % path)
            return {"url": url, "status": 200, "data": data, "fetched_at": entry["fetched_at"]}
        if absent:
            return {"url": url, "status": int(absent.group(1)), "data": None, "fetched_at": entry["fetched_at"]}
        if url.startswith("%s/datasets/%s/resolve/%s/" % (HUB, REGISTRY, self.registry_commit)):
            got = super()._fetch(url)                     # the registry's table is not kept with a card
            if entry and entry.get("sha256") and hashlib.sha256(got["data"] or b"").hexdigest() != entry["sha256"]:
                raise web.FetchError("the registry's table is not the one the earlier run used (%s)" % url)
            return got
        raise web.FetchError("not among the documents of the earlier run, and a run from stored sources fetches nothing else (%s)" % url)


def document(name, got):
    """How a fetched document is listed in evidence.json."""
    entry = {"name": name, "url": got["url"], "fetched_at": got["fetched_at"],
             "status": "fetched" if got["data"] is not None else "%s (HTTP %s)" % (ABSENT[got["status"]], got["status"])}
    if got["data"] is not None:
        entry["sha256"] = hashlib.sha256(got["data"]).hexdigest()
    return entry


def hub_record(run, repo_id):
    """(record, fetch) of a repository. record is None when Hugging Face does not give it. Raises SetAside
    for a model that is set aside, before anything is asked."""
    if run.is_set_aside(repo_id):
        raise SetAside("the model is set aside until the reading instructions are frozen, so nothing about it is fetched")
    got = run.get("%s/api/models/%s" % (HUB, repo_id))
    return (json.loads(got["data"]) if got["data"] is not None else None), got


def collect(run, repo_id):
    """The sources of one model: its Hub record, then config.json and README.md at the commit of that record.
    Returns {'record', 'retrieved', 'config', 'readme', 'documents', 'files'}. config and readme are None
    when the file could not be had, and its entry in documents says why."""
    run.start(repo_id)
    record, got = hub_record(run, repo_id)
    if record is None:
        raise NoRecord("the repository %s (HTTP %s), so it is gone or private" % (ABSENT[got["status"]], got["status"]))
    if run.is_set_aside(record.get("id")):                 # asked for under an old name of the repository
        raise SetAside("Hugging Face answers under the name of a model that is set aside, so no card is built and its record is not used")
    out = {"record": record, "retrieved": got["fetched_at"], "config": None, "readme": None,
           "documents": [document("hub_record.json", got)], "files": {"hub_record.json": got["data"]}}
    for name in ("config.json", "README.md"):
        got = run.get("%s/%s/resolve/%s/%s" % (HUB, record["id"], record["sha"], name))
        entry = document(name, got)
        if got["data"] is not None:
            out["files"][name] = got["data"]
            text = got["data"].decode("utf-8", "replace")
            if name == "README.md":
                out["readme"] = text
            else:
                try:
                    out["config"] = json.loads(text)
                except ValueError:
                    pass
                if not isinstance(out["config"], dict):
                    out["config"], entry["status"] = None, "fetched, but it holds no JSON object"
        out["documents"].append(entry)
    return out


def registry(run):
    """EvalEval's registry as it stands: {'revision', 'models', 'manifest', 'documents'}. models gives the row
    {'id', 'org_id'} of a model, under its Hub id and under the id the registry holds it by."""
    def need(got):
        if got["data"] is None:
            raise web.FetchError("the registry %s (HTTP %s, %s)" % (ABSENT[got["status"]], got["status"], got["url"]))
        return got["data"]

    commit = getattr(run, "registry_commit", None) or json.loads(need(run.get("%s/api/datasets/%s" % (HUB, REGISTRY))))["sha"]
    base = "%s/datasets/%s/resolve/%s/" % (HUB, REGISTRY, commit)
    manifest, table = run.get(base + "manifest.json"), run.get(base + "canonical_models.parquet")
    models = {}
    for row in pq.read_table(io.BytesIO(need(table)), columns=["id", "org_id", "metadata"]).to_pylist():
        models.setdefault(row["id"], {"id": row["id"], "org_id": row["org_id"]})
        hub_id = json.loads(row["metadata"] or "{}").get("hf_id")
        if hub_id:
            models[hub_id] = models[row["id"]]
    return {"revision": json.loads(need(manifest))["seed_git_sha"][:8], "models": models, "manifest": manifest["data"],
            "documents": [document("registry_manifest.json", manifest), document("registry_canonical_models.parquet", table)]}
