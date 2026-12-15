"""Shared helpers of the tests. Nothing here uses the network.

A StoredRun answers every address from files on disk: the sample of 30 November (Hub record, config.json
and README of 143 registry models), the sources of the 15 cards of the old pipeline, the records in
tests/stored, and the local copy of EvalEval's registry tables. An address it has no file for is
answered like Hugging Face answers for a repository that is gone (HTTP 401) or a file that is missing (404).
The stored files are in tests/reference and tests/stored. The texts of papers are not in the repository
(NOTICE.md), and a test that asks for one is skipped without them.
"""
import json
import os
import re
import urllib.request

import pytest

from modelcards import __main__ as command
from modelcards import card, llm, read, sources, web

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFERENCE = os.path.join(ROOT, "tests", "reference")
SAMPLE = os.path.join(REFERENCE, "registry-sample")
REGISTRY = os.path.join(REFERENCE, "registry")
PAPERS = os.path.join(REFERENCE, "papers")
OLD_CARDS = os.path.join(REFERENCE, "first-cards")
STORED = os.path.join(ROOT, "tests", "stored")
GRANITE = "ibm-granite/granite-3.1-8b-instruct"
SAMPLE_IDS = [m["id"] for m in json.load(open(os.path.join(SAMPLE, "data", "sample.json")))["models"]]
FETCH_LOG = {x["id"]: x for x in json.load(open(os.path.join(SAMPLE, "data", "fetch_hub_log.json")))}
OLD_FOLDERS = {name.lower(): name for name in os.listdir(OLD_CARDS)}      # the Hub does not mind the case of an id


def key(repo_id):
    return repo_id.replace("/", "__")


def stored_file(repo_id, name):
    """Path of a stored source of a model, or None. name is hub_record.json, config.json or README.md."""
    in_sample = {"hub_record.json": ("hub", ".json"), "config.json": ("config", ".json"), "README.md": ("readmes", ".md")}[name]
    for path in (os.path.join(SAMPLE, "data", in_sample[0], key(repo_id) + in_sample[1]),
                 os.path.join(OLD_CARDS, OLD_FOLDERS.get(key(repo_id).lower(), "-"), "sources", name),
                 os.path.join(STORED, key(repo_id), name)):
        if os.path.exists(path):
            return path
    return None


def record_of(repo_id):
    return json.load(open(stored_file(repo_id, "hub_record.json")))


def readme_of(repo_id):
    """The README as the pipeline sees it: the stored bytes, decoded."""
    return open(stored_file(repo_id, "README.md"), "rb").read().decode("utf-8", "replace")


def paper_text(arxiv_id):
    if not os.path.isdir(PAPERS):
        pytest.skip("needs the texts of papers, which are not in the repository")
    path = os.path.join(PAPERS, arxiv_id + ".txt")
    if not os.path.exists(path):
        raise web.FetchError("HTTP 404 (no stored text of %s)" % arxiv_id)
    return open(path, errors="replace").read(), {}


class StoredRun(sources.Run):
    """A run that reads stored files. aliases maps an old repo id to the id under which its files are stored.
    without lists (repo id, file name) pairs that are answered as missing."""

    def __init__(self, out_root, aliases=None, without=(), set_aside=()):
        super().__init__(out_root, set_aside=set_aside)
        self.aliases, self.without = aliases or {}, set(without)

    def _fetch(self, url):
        got = {"url": url, "status": 200, "data": None, "fetched_at": "2026-11-30T12:00:00Z"}
        path, missing = None, 404
        m = re.fullmatch(re.escape(sources.HUB) + r"/api/models/(.+)", url)
        if m:
            path, missing = stored_file(self.aliases.get(m.group(1), m.group(1)), "hub_record.json"), 401
        m = re.fullmatch(re.escape(sources.HUB) + r"/(.+)/resolve/[0-9a-f]{40}/(config\.json|README\.md)", url)
        if m and (m.group(1), m.group(2)) not in self.without:
            path = stored_file(m.group(1), m.group(2))
            if m.group(2) == "config.json" and path is None and m.group(1) in FETCH_LOG:
                missing = int(FETCH_LOG[m.group(1)]["config"].split()[-1])
        if url.endswith("/api/datasets/" + sources.REGISTRY):
            got["data"] = json.dumps({"sha": "0" * 40}).encode()
        for name in ("manifest.json", "canonical_models.parquet"):
            if url.endswith("/resolve/%s/%s" % ("0" * 40, name)):
                path = os.path.join(REGISTRY, "flat_" + name)
        if path:
            got["data"] = open(path, "rb").read()
        elif got["data"] is None:
            got["status"] = missing
        return got


def answer(repo_id, field, value, quote, about="model"):
    """An answer as read.py is to give it, with the place of `quote` in the stored README of the model."""
    readme = readme_of(repo_id)
    start = readme.index(quote)
    lines = [readme.count("\n", 0, start) + 1, readme.count("\n", 0, start + len(quote)) + 1]
    passage = {"from": 1, "to": 1, "line_from": lines[0], "line_to": lines[1], "quote": quote}
    if field == read.RISKS:
        passage["quotation"] = read.plain(readme, start, start + len(quote))
        passage["heading"] = read.heading(next(s for s in read.split(readme) if s.n and s.start <= start < s.end))
    return {"field": field, "value": value, "about": about, "passages": [passage]}


def reading(*answers, status="read", refused=(), problems=()):
    """A stand-in for read.read_readme that gives these answers."""
    return lambda repo_id, readme_text, lineage, log_dir: {
        "status": status, "answers": list(answers), "refused": list(refused), "problems": list(problems)}


@pytest.fixture(autouse=True)
def no_call_to_the_reading_model_and_no_network(monkeypatch):
    """No test reaches the reading model or the network. A test that needs a reply makes one with model_says,
    and a test that needs an answer of the web makes one too (test_v2_run.online). No test reads the file of the
    draw with the models that are set aside. A test that needs such a list writes its own."""
    def refuse(what):
        def stop(*args, **kwargs):
            raise AssertionError("a test " + what)
        return stop
    monkeypatch.setattr(llm, "call", refuse("called the reading model"))
    monkeypatch.setattr(urllib.request, "urlopen", refuse("reached the network"))
    monkeypatch.setattr(command, "SET_ASIDE", os.path.join(ROOT, "tests", "no list of the draw"))


def pytest_configure(config):
    config.addinivalue_line("markers", "five_fields: the test runs as a run does by default, without the quotations")


@pytest.fixture(autouse=True)
def quotations_as_the_test_needs_them(monkeypatch, request):
    """A run reads five fields and writes no section risks since 3 December 2026 (read.QUOTATIONS is False). The
    tests written before that day read six fields, so they run with the quotations switched on, which is the
    optional addition. A test marked five_fields runs as a run does by default."""
    monkeypatch.setattr(read, "QUOTATIONS", "five_fields" not in request.keywords)


@pytest.fixture
def model_says(monkeypatch):
    """model_says(*answers) stands in for the reading model: it replies with the id of the request, these answers
    (dicts or raw lines) and the closing line. request gives another id, done=False leaves the closing line out,
    finish is the finish reason, error makes the call fail. Returns the list of requests that were made."""
    def use(*answers, request=None, done=True, finish="stop", error=None):
        asked = []

        def call(system, user, log_dir, max_tokens=20000):
            asked.append({"system": system, "user": user, "log_dir": log_dir})
            if error:
                raise llm.LLMError(error)
            lines = [json.dumps({"request": request or re.search(r"Request id: (\w+)", user).group(1)})]
            lines += [a if isinstance(a, str) else json.dumps(a, ensure_ascii=False) for a in answers] + (['{"done": true}'] if done else [])
            return {"text": "\n".join(lines), "finish": finish, "usage": {"prompt_tokens": 100, "completion_tokens": 10, "cost": 0.0001}}

        monkeypatch.setattr(llm, "call", call)
        return asked
    return use


@pytest.fixture(scope="session")
def registry(tmp_path_factory):
    return sources.registry(StoredRun(str(tmp_path_factory.mktemp("registry"))))


@pytest.fixture
def build(tmp_path, registry):
    """build(repo_id, read_readme=None, **run settings) -> (card, evidence, what card.build returned).
    Without read_readme the card is built like with --no-read. read_readme=True reads with read.py itself
    (the reply then comes from model_says). Cards land in tmp_path."""
    def do(repo_id, read_readme=None, **settings):
        done = card.build(repo_id, str(tmp_path), StoredRun(str(tmp_path), **settings), registry, read=read_readme is not None,
                          text_of=paper_text, **({"read_readme": read_readme} if callable(read_readme) else {}))
        return (json.load(open(os.path.join(done["folder"], "card.json"))),
                json.load(open(os.path.join(done["folder"], "evidence.json"))), done)
    return do
