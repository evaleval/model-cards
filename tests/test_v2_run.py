"""A run fetches fresh, the registry is read from its tables, and the command line lists what failed."""
import io
import json
import os
import re
import sys
import urllib.error

import pytest

from conftest import GRANITE, REGISTRY, StoredRun, paper_text
from modelcards import __main__ as command
from modelcards import card, llm, paper, read, sources, web


class Web:
    """Stands in for urllib.request.urlopen: answers in turn with bytes or with an HTTP error code."""

    def __init__(self, *answers):
        self.answers, self.asked = list(answers), []

    def __call__(self, request, timeout=None):
        self.asked.append((request.full_url, request.get_header("User-agent")))
        answer = self.answers.pop(0) if len(self.answers) > 1 else self.answers[0]
        if isinstance(answer, int):
            raise urllib.error.HTTPError(request.full_url, answer, "error", {}, io.BytesIO(b""))
        return io.BytesIO(answer)


@pytest.fixture
def online(monkeypatch):
    def use(*answers):
        fake = Web(*answers)
        monkeypatch.setattr(sources.urllib.request, "urlopen", fake)
        monkeypatch.setattr(sources.time, "sleep", lambda seconds: None)
        return fake
    return use


def test_every_run_fetches_again_and_asks_once(tmp_path, online):
    fake = online(b"first", b"second")
    run = sources.Run(str(tmp_path))
    got = run.get("https://huggingface.co/api/models/a/b")
    assert got["data"] == b"first" and run.get("https://huggingface.co/api/models/a/b") is got and len(fake.asked) == 1
    assert fake.asked[0] == ("https://huggingface.co/api/models/a/b", web.AGENT)
    assert got["fetched_at"].endswith("Z") and len(got["fetched_at"]) == 20
    kept = [f for f in os.listdir(run.folder) if not f.endswith(".json")]              # the bytes, in the folder of the run
    assert run.folder.startswith(str(tmp_path)) and open(os.path.join(run.folder, kept[0]), "rb").read() == b"first"
    assert sources.Run(str(tmp_path)).get("https://huggingface.co/api/models/a/b")["data"] == b"second" and len(fake.asked) == 2


def test_nothing_of_the_hub_comes_from_the_old_cache(tmp_path, online, monkeypatch):
    monkeypatch.setattr(web, "get", lambda *a, **k: pytest.fail("the old cache was asked"))
    online(json.dumps({"id": "a/b", "sha": "0" * 40}).encode())
    assert sources.collect(sources.Run(str(tmp_path)), "a/b")["record"]["id"] == "a/b"


def test_a_login_or_a_missing_file_is_an_answer_and_any_other_failure_is_an_error(tmp_path, online):
    for code, words in ((401, "needs a login (HTTP 401)"), (403, "needs a login (HTTP 403)"), (404, "is not there (HTTP 404)")):
        fake = online(code)
        got = sources.Run(str(tmp_path)).get("https://huggingface.co/x")
        assert got["data"] is None and got["status"] == code and len(fake.asked) == 1
        assert sources.document("config.json", got)["status"] == words
    fake = online(503, 500, b"at last")
    assert sources.Run(str(tmp_path)).get("https://huggingface.co/x")["data"] == b"at last" and len(fake.asked) == 3
    fake = online(503)
    with pytest.raises(web.FetchError) as e:
        sources.Run(str(tmp_path)).get("https://huggingface.co/x")
    assert str(e.value) == "HTTP 503 (https://huggingface.co/x)" and len(fake.asked) == 3
    fake = online(400)
    with pytest.raises(web.FetchError):
        sources.Run(str(tmp_path)).get("https://huggingface.co/x")
    assert len(fake.asked) == 1


def test_a_config_that_is_no_json_object_is_listed_as_such(tmp_path, online):
    online(json.dumps({"id": "a/b", "sha": "0" * 40}).encode(), b"[1, 2]", b"# a README")
    src = sources.collect(sources.Run(str(tmp_path)), "a/b")
    assert src["config"] is None and src["readme"] == "# a README"
    assert [d["status"] for d in src["documents"]] == ["fetched", "fetched, but it holds no JSON object", "fetched"]


def test_the_registry_is_read_from_its_tables(registry):
    assert registry["revision"] == json.load(open(os.path.join(REGISTRY, "flat_manifest.json")))["seed_git_sha"][:8] == "f84e8aec"
    assert registry["models"][GRANITE] == {"id": GRANITE, "org_id": "ibm"}
    assert len(registry["models"]) == 8306 and json.loads(registry["manifest"])["row_counts"]["canonical_models"] == 8306
    assert [d["name"] for d in registry["documents"]] == ["registry_manifest.json", "registry_canonical_models.parquet"]
    assert "/datasets/evaleval/entity-registry-data/resolve/" in registry["documents"][1]["url"]


def test_a_run_can_be_held_to_one_commit_of_the_registry(tmp_path, monkeypatch, capsys):
    """14 December 2026: a long run, or several side by side, must look every id up in the same registry."""
    commit, asked = "a2b331e7f56ab327f1f0c3d4658d3b7283079b06", []

    class Pinned(StoredRun):
        def _fetch(self, url):
            asked.append(url)
            for name in ("manifest.json", "canonical_models.parquet"):
                if url.endswith("/resolve/%s/%s" % (commit, name)):
                    return {"url": url, "status": 200, "data": open(os.path.join(REGISTRY, "flat_" + name), "rb").read(),
                            "fetched_at": "2026-11-30T12:00:00Z"}
            return super()._fetch(url)

    monkeypatch.setattr(sources, "Run", Pinned)
    monkeypatch.setattr(paper, "text", paper_text)
    out = str(tmp_path / "out")
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, "--no-read", "--out", out, "--set-aside", "none", "--registry-commit", commit])
    with pytest.raises(SystemExit) as stop:
        command.main()
    assert stop.value.code == 0
    evidence = json.load(open(os.path.join(out, GRANITE.replace("/", "__"), "evidence.json")))
    registry_documents = [d["url"] for d in evidence["documents"] if d["name"].startswith("registry_")]
    assert len(registry_documents) == 2 and all("/resolve/%s/" % commit in url for url in registry_documents)
    assert not [url for url in asked if url.endswith("/api/datasets/" + sources.REGISTRY)]          # the newest commit is not asked for
    for wrong in (["--registry-commit", "a2b331e7"], ["--registry-commit", commit, "--stored", out]):
        monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, "--no-read", "--out", str(tmp_path / "other"), *wrong])
        with pytest.raises(SystemExit) as stop:
            command.main()
        assert stop.value.code == 2
    run = sources.Run(str(tmp_path / "plain"))
    assert getattr(run, "registry_commit", None) is None                                            # without the option: as it stands


def test_the_command_line_writes_cards_and_lists_what_failed(tmp_path, monkeypatch, capsys, model_says):
    out, listed = str(tmp_path / "out"), tmp_path / "models.txt"
    listed.write_text("NbAiLab/nb-llama-3.1-8B-sft\n\nhotmailuser/FalconSlerp6-7B\n")
    monkeypatch.setattr(sources, "Run", StoredRun)
    monkeypatch.setattr(paper, "text", lambda arxiv_id: pytest.fail("a paper was fetched"))

    def run(*arguments):
        monkeypatch.setattr(sys, "argv", ["modelcards", "build", *arguments, "--out", out])
        with pytest.raises(SystemExit) as e:
            command.main()
        return e.value.code, json.load(open(os.path.join(out, "failed.json")))

    code, failed = run(GRANITE, "--list", str(listed), "--no-read")
    assert code == 1 and list(failed) == ["hotmailuser/FalconSlerp6-7B"]
    assert failed["hotmailuser/FalconSlerp6-7B"]["reason"] == "the repository needs a login (HTTP 401), so it is gone or private"
    assert failed["hotmailuser/FalconSlerp6-7B"]["card"] is False and failed["hotmailuser/FalconSlerp6-7B"]["run"]
    assert sorted(d for d in os.listdir(out) if "__" in d) == ["NbAiLab__nb-llama-3.1-8B-sft", "ibm-granite__granite-3.1-8b-instruct"]
    assert "2 of 3 cards written" in capsys.readouterr().out

    code, failed = run(GRANITE, "--no-read")                      # the list keeps the failure of the earlier run
    assert code == 0 and list(failed) == ["hotmailuser/FalconSlerp6-7B"]

    model_says(done=False)                                        # with reading, and the reply is cut off
    code, failed = run(GRANITE)
    assert code == 1 and failed[GRANITE]["card"] is True
    assert failed[GRANITE]["reason"] == "the README was not read in full (read in part): the reply was cut off before its closing line"
    asked = model_says()                                          # read again, so it leaves the list
    code, failed = run(GRANITE)
    assert code == 0 and list(failed) == ["hotmailuser/FalconSlerp6-7B"] and len(asked) == 1
    assert os.listdir(os.path.join(out, "ibm-granite__granite-3.1-8b-instruct", "calls")) == []       # the stand-in stores nothing


def test_the_command_line_fetches_nothing_about_a_model_that_is_set_aside(tmp_path, monkeypatch, capsys):
    other, base, asked = "NbAiLab/nb-llama-3.1-8B-sft", "ibm-granite/granite-3.1-8b-base", []
    draw = tmp_path / "draw.json"
    draw.write_text(json.dumps({"held_out_heavy": [other], "held_out_random": [base], "dropped": ["CultriX/SeQwence-14Bv3"]}))

    class Watched(StoredRun):
        def _fetch(self, url):
            asked.append(url)
            return super()._fetch(url)

    def run(*arguments):
        del asked[:]
        monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, other.upper(), "--no-read", "--out", str(tmp_path / "out"), *arguments])
        with pytest.raises(SystemExit) as e:
            command.main()
        evidence = json.load(open(tmp_path / "out" / "ibm-granite__granite-3.1-8b-instruct" / "evidence.json"))
        return (e.value.code, json.load(open(tmp_path / "out" / "failed.json")), capsys.readouterr().out,
                evidence["fields"]["training_context.data_cutoff"]["chat_template"]["value"])

    monkeypatch.setattr(sources, "Run", Watched)
    monkeypatch.setattr(paper, "text", paper_text)
    code, failed, said, template = run("--set-aside", str(draw))
    assert code == 1 and failed[other.upper()]["card"] is False and template is None
    assert failed[other.upper()]["reason"] == "the model is set aside until the reading instructions are frozen, so nothing about it is fetched"
    assert "2 models are set aside, and nothing about them is fetched" in said
    assert asked and not [url for url in asked if other.lower() in url.lower() or base in url]
    assert other not in said and base not in said                            # no id of the list is printed, only the one that was asked for
    monkeypatch.setattr(command, "SET_ASIDE", str(draw))                     # without the option the file of the draw is used
    code, failed, said, template = run()
    assert code == 1 and "2 models are set aside" in said and template is None
    assert not [url for url in asked if other.lower() in url.lower() or base in url]
    code, failed, said, template = run("--set-aside", "none")                # the guard turned off
    assert code == 0 and failed == {} and "0 models are set aside" in said and template == "2024-04"
    assert [url for url in asked if url.endswith("/api/models/" + base)]


def test_a_paper_that_cannot_be_fetched_lists_the_model_until_a_run_gets_it(tmp_path, monkeypatch, capsys):
    merge, arxiv = "CultriX/SeQwence-14Bv3", {"answers": False}

    def text(arxiv_id):
        if not arxiv["answers"]:
            raise web.FetchError("HTTP 503 (https://arxiv.org/pdf/%s)" % arxiv_id)
        return paper_text(arxiv_id)

    def run():
        with pytest.raises(SystemExit) as e:
            command.main()
        return e.value.code, json.load(open(tmp_path / "failed.json")), json.load(open(tmp_path / "CultriX__SeQwence-14Bv3" / "evidence.json"))

    monkeypatch.setattr(sources, "Run", StoredRun)
    monkeypatch.setattr(paper, "text", text)
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", merge, GRANITE, "--no-read", "--out", str(tmp_path)])
    code, failed, evidence = run()
    assert code == 1 and list(failed) == [merge] and failed[merge]["card"] is True
    assert failed[merge]["reason"] == (
        "not every paper that the README names could be fetched: https://arxiv.org/abs/2311.03099 (HTTP 503 (https://arxiv.org/pdf/2311.03099)), "
        "https://arxiv.org/abs/2306.01708 (HTTP 503 (https://arxiv.org/pdf/2306.01708))")
    assert evidence["fields"]["links.tech_report"]["reason"] == (
        "the README names 2 arXiv papers. 2 could not be fetched, and none of the others holds the name of the model")
    printed = capsys.readouterr().out
    assert "INCOMPLETE: not every paper that the README names could be fetched" in printed and "2 of 2 cards written, 1 listed" in printed
    arxiv["answers"] = True                               # the next run tries again
    code, failed, evidence = run()
    assert code == 0 and failed == {}
    assert evidence["fields"]["links.tech_report"]["reason"] == "none of the 2 arXiv papers that the README names holds the name of the model"


def test_the_spending_limit_ends_the_run(tmp_path, monkeypatch, capsys):
    gone, second, third = "hotmailuser/FalconSlerp6-7B", "NbAiLab/nb-llama-3.1-8B-sft", "CultriX/SeQwence-14Bv3"
    limit, asked = "spending limit of 5.00 USD for one run reached (MODELCARDS_MAX_USD)", []

    def call(fails_with):
        def answer(system, user, log_dir, max_tokens=20000):
            asked.append(re.search(r"Hugging Face repository (\S+)\. ", user).group(1))
            if len(asked) == 2:                           # the second call of a run
                raise fails_with
            reply = '{"request": "%s"}\n{"done": true}' % re.search(r"Request id: (\w+)", user).group(1)
            return {"text": reply, "finish": "stop", "usage": {"prompt_tokens": 100, "completion_tokens": 10, "cost": 0.0001}}
        return answer

    def run(out):
        monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, gone, second, third, "--out", str(out)])
        with pytest.raises(SystemExit) as e:
            command.main()
        return e.value.code, json.load(open(out / "failed.json")), sorted(d for d in os.listdir(out) if "__" in d)

    monkeypatch.setattr(sources, "Run", StoredRun)
    monkeypatch.setattr(paper, "text", paper_text)
    monkeypatch.setattr(llm, "call", call(llm.SpendingLimit(limit)))
    code, failed, cards = run(tmp_path / "stopped")
    assert code == 1 and asked == [GRANITE, second] and cards == ["ibm-granite__granite-3.1-8b-instruct"]
    assert {m: (e["reason"], e["card"]) for m, e in failed.items()} == {
        gone: ("the repository needs a login (HTTP 401), so it is gone or private", False),
        second: ("not built, because the run stopped: " + limit, False),
        third: ("not built, because the run stopped: " + limit, False)}
    said = capsys.readouterr()
    assert "RUN STOPPED at %s: %s. 2 of 4 models are listed as not built." % (second, limit) in said.err
    assert "1 of 4 cards written, 3 listed" in said.out

    # any other failure of a call does not end the run: that card is written without its read fields, and the next model is built
    del asked[:]
    monkeypatch.setattr(llm, "call", call(llm.LLMError("HTTP 503: no provider")))
    code, failed, cards = run(tmp_path / "went_on")
    assert code == 1 and asked == [GRANITE, second, third] and len(cards) == 3
    assert {m: (e["reason"], e["card"]) for m, e in failed.items()} == {
        gone: ("the repository needs a login (HTTP 401), so it is gone or private", False),
        second: ("the README was not read in full (not read): the call to the reading model failed: HTTP 503: no provider", True)}


def test_without_the_registry_no_card_is_written(tmp_path, monkeypatch):
    class NoRegistry(StoredRun):
        def _fetch(self, url):
            if "entity-registry-data" in url:
                raise web.FetchError("HTTP 503 (%s)" % url)
            return super()._fetch(url)

    monkeypatch.setattr(sources, "Run", NoRegistry)
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, "--no-read", "--out", str(tmp_path)])
    with pytest.raises(SystemExit) as e:
        command.main()
    failed = json.load(open(tmp_path / "failed.json"))
    assert e.value.code == 1 and failed[GRANITE]["reason"].startswith("EvalEval's registry could not be read: HTTP 503")
    assert [d for d in os.listdir(tmp_path) if "__" in d] == []


# ------------------------------------------------------------------ a run from the documents an earlier run kept

def test_a_run_from_stored_sources_builds_the_same_card_and_fetches_nothing_about_a_model(tmp_path, registry, build, online, monkeypatch, capsys):
    first, evidence, done = build(GRANITE)                                     # an earlier run, built like with --no-read
    earlier = str(tmp_path)
    again = sources.Stored(str(tmp_path / "again"), earlier)
    assert again.requested == [GRANITE] and again.registry_commit == "0" * 40
    rebuilt = card.build(GRANITE, str(tmp_path / "again"), again, registry, read=False, text_of=paper_text)
    assert json.load(open(os.path.join(rebuilt["folder"], "card.json"))) == first          # the time of the documents included
    kept = json.load(open(os.path.join(rebuilt["folder"], "evidence.json")))
    assert [(d["name"], d["status"], d.get("sha256")) for d in kept["documents"]] == [(d["name"], d["status"], d.get("sha256")) for d in evidence["documents"]]
    assert "base_model__ibm-granite__granite-3.1-8b-base.json" in os.listdir(os.path.join(rebuilt["folder"], "sources"))

    with pytest.raises(web.FetchError, match="not among the documents of the earlier run"):
        again.get(sources.HUB + "/api/models/Qwen/Qwen2.5-7B")                  # nothing new about a model is fetched
    table = "%s/datasets/%s/resolve/%s/canonical_models.parquet" % (sources.HUB, sources.REGISTRY, "0" * 40)
    the_table = open(os.path.join(REGISTRY, "flat_canonical_models.parquet"), "rb").read()
    fake = online(the_table)                                                   # the registry's table is not kept with a card
    assert again.get(table)["data"] == the_table and [url for url, _ in fake.asked] == [table]
    with pytest.raises(web.FetchError):                                        # and of the registry only the commit of the earlier run
        again.get(table.replace("0" * 40, "1" * 40))
    online(b"another table")                                                   # a table that is not the one of the earlier run is refused
    with pytest.raises(web.FetchError, match="not the one the earlier run used"):
        sources.Stored(str(tmp_path / "fourth"), earlier).get(table)

    asked = []

    class Probe(sources.Stored):
        def get(self, url):
            asked.append(url)
            raise web.FetchError("stop")
    with pytest.raises(web.FetchError):
        sources.registry(Probe(str(tmp_path / "probe"), earlier))
    assert asked == ["%s/datasets/%s/resolve/%s/manifest.json" % (sources.HUB, sources.REGISTRY, "0" * 40)]     # the commit is not asked for

    readme = os.path.join(done["folder"], "sources", "README.md")              # a kept file that was changed is refused
    with open(readme, "ab") as f:
        f.write(b"one more line")
    with pytest.raises(web.FetchError, match="not the one the earlier run fetched"):
        card.build(GRANITE, str(tmp_path / "third"), sources.Stored(str(tmp_path / "third"), earlier), registry, read=False, text_of=paper_text)


def test_the_command_line_builds_every_card_of_a_stored_folder(tmp_path, monkeypatch, capsys, build, registry):
    build(GRANITE)
    monkeypatch.setattr(sources, "registry", lambda run: registry)
    monkeypatch.setattr(paper, "text", paper_text)
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", "--no-read", "--stored", str(tmp_path), "--out", str(tmp_path / "again"), "--set-aside", "none"])
    with pytest.raises(SystemExit) as exit:
        command.main()
    assert exit.value.code == 0 and "1 of 1 cards written" in capsys.readouterr().out
    assert json.load(open(tmp_path / "again" / GRANITE.replace("/", "__") / "card.json"))["identity"]["model_id"] == GRANITE


# ------------------------------------------------------------------ a run from the replies an earlier run kept

@pytest.mark.five_fields
def test_a_run_from_stored_replies_asks_nobody_and_checks_the_reply_again(tmp_path, registry, build, model_says, monkeypatch, capsys):
    """16 December 2026, --stored-replies: a card is built again from the documents and the reply that an earlier run
    kept. A check that came after that run reaches the card, and the reading model is not asked."""
    from test_v2_read import granite_reply
    model_says(*granite_reply())
    first, evidence, done = build(GRANITE, True)
    call, earlier = evidence["run"]["reading"]["call"], str(tmp_path)
    kept = os.path.join(done["folder"], "calls", "README.md")                  # what llm.call keeps of a call
    os.makedirs(kept, exist_ok=True)
    lines = [json.dumps({"request": call["request_id"]})] + [json.dumps(a, ensure_ascii=False) for a in granite_reply()] + ['{"done": true}']
    for name, content in (("request.json", {"model": "a model"}),
                          ("response.json", {"choices": [{"message": {"content": "\n".join(lines)}, "finish_reason": "stop"}],
                                             "usage": {"prompt_tokens": 100, "completion_tokens": 10, "cost": 0.0001}})):
        with open(os.path.join(kept, name), "w") as f:
            json.dump(content, f)

    def nobody(*args, **kwargs):
        raise AssertionError("the reading model was asked")
    monkeypatch.setattr(llm, "call", nobody)

    def again(name):
        out = str(tmp_path / name)
        folder = card.build(GRANITE, out, sources.Stored(out, earlier), registry, text_of=paper_text, read_readme=read.from_stored(earlier))["folder"]
        return json.load(open(os.path.join(folder, "card.json"))), json.load(open(os.path.join(folder, "evidence.json"))), folder

    same, kept_evidence, folder = again("again")
    assert same == first and kept_evidence["fields"] == evidence["fields"] and kept_evidence["refused"] == evidence["refused"]
    assert kept_evidence["run"]["reading"] == dict(evidence["run"]["reading"], call=dict(call, asked_in_run=evidence["run"]["id"]))
    assert sorted(os.listdir(os.path.join(folder, "calls", "README.md"))) == ["request.json", "response.json"]
    assert open(os.path.join(folder, "calls", "README.md", "response.json")).read() == open(os.path.join(kept, "response.json")).read()

    out = str(tmp_path / "once more")                                          # built again from the cards that were built again
    once_more = card.build(GRANITE, out, sources.Stored(out, str(tmp_path / "again")), registry, text_of=paper_text,
                           read_readme=read.from_stored(str(tmp_path / "again")))["folder"]
    assert json.load(open(os.path.join(once_more, "evidence.json")))["run"]["reading"] == kept_evidence["run"]["reading"]   # the run that asked
    assert json.load(open(os.path.join(once_more, "card.json"))) == first

    monkeypatch.setitem(read.STEP_WORDS, "aligned", ("a word that no README holds",))          # a check that is stricter than the one of the earlier run
    stricter, its_evidence, _ = again("stricter")
    assert first["training_context"]["adaptations"] == ["instruction-tuned", "aligned"] and stricter["training_context"]["adaptations"] == ["instruction-tuned"]
    assert [r["reason"] for r in its_evidence["refused"] if r["field"] == "training_context.adaptations"] == [
        "left out, because the passage holds no word for the step: aligned"]
    assert dict(stricter, training_context=None) == dict(first, training_context=None)

    os.remove(os.path.join(kept, "response.json"))                             # a call that had failed stays as the earlier run noted it
    failed = {"status": "not read", "problems": ["the call to the reading model failed: HTTP 500"], "call": call}
    with open(os.path.join(done["folder"], "evidence.json"), "w") as f:
        json.dump(dict(evidence, run=dict(evidence["run"], reading=failed)), f)
    unread = again("no reply")[1]
    assert unread["run"]["reading"] == dict(failed, call=dict(call, asked_in_run=evidence["run"]["id"]))
    assert unread["fields"]["training_context.adaptations"]["reason"].startswith("the README was not read in full (not read)")

    for wrong in (["--stored-replies"], ["--stored-replies", "--stored", earlier, "--no-read"]):
        monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, "--out", str(tmp_path / "by command")] + wrong)
        with pytest.raises(SystemExit) as exit:
            command.main()
        assert exit.value.code == 2 and "--stored-replies goes together with --stored" in capsys.readouterr().err
