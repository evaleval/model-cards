"""The reading since 3 December 2026: no quotations in the request, three rule fixes, one reading.

    a run asks for five fields, and its card has no section risks
    the name of a repository with instruct or chat counts as instruction-tuned
    a code repository may stand under a GitHub account that begins with the developers' name, and a cookbook is none
    a sign for about before a cutoff date is read
"""
import json
import os
import sys

import pytest

from conftest import GRANITE, StoredRun, paper_text, reading
from modelcards import __main__ as command
from modelcards import card, paper, read, sources
from modelcards.card import CODE, CUTOFF, STEPS
from modelcards.read import RISKS
from test_v2_card import granite_answers
from test_v2_read import granite_reply
from test_v2_schema import EXAMPLE

BLOB = "https://huggingface.co/x/y/blob/0/README.md"


def an(field, value, about="model"):
    """An answer with a made-up place, for from_readme."""
    return {"field": field, "value": value, "about": about,
            "passages": [{"from": 1, "to": 1, "line_from": 1, "line_to": 1, "section": [], "quote": "words of the README"}]}


def steps_of(repo_id, *answers, why_unread=None):
    entries, refused = card.from_readme({"id": repo_id}, {"answers": list(answers), "refused": []}, why_unread, {"x"}, BLOB)
    return entries[STEPS]


# ------------------------------------------------------------------ five fields

@pytest.mark.five_fields
def test_a_run_asks_for_five_fields():
    assert read.QUOTATIONS is False
    task = read.task_text("example/Tiny-7B-Chat", [], "abcd1234")
    asked = [line.split(":")[0] for line in task.split("Fields:\n")[1].split("\n")]
    assert asked == ["- " + path for path in read.READ[:5]] and RISKS not in task
    sent = read.system_text() + task
    for word in ("six", "quotation", "limitation", "usage-condition", "safeguard"):
        assert word not in sent, word


@pytest.mark.five_fields
def test_the_card_of_a_run_has_no_section_risks(build):
    built, evidence, done = build(GRANITE, reading(*granite_answers()))       # the reading model answers for the quotations all the same
    assert "risks" not in built and dict(built, record=None) == {k: v for k, v in dict(EXAMPLE, record=None).items() if k != "risks"}
    assert not [path for path in evidence["fields"] if path.startswith("risks.")] and len(evidence["fields"]) == 32
    assert done["incomplete"] is None


@pytest.mark.five_fields
def test_a_quotation_that_was_not_asked_for_is_refused(build, model_says):
    model_says({"field": RISKS, "from": 1, "to": 1, "starts": "anything", "about": "model", "value": "limitation"})
    built, evidence, done = build(GRANITE, True)
    assert [(r["field"], r["reason"]) for r in evidence["refused"]] == [(RISKS, "the field was not asked for")]
    assert "risks" not in built and done["incomplete"] is None


def test_with_the_switch_the_quotations_are_read_as_before(build):
    assert read.QUOTATIONS is True                                            # the tests written before 3 December run like this
    built, evidence, done = build(GRANITE, reading(*granite_answers()))
    assert built["risks"] == EXAMPLE["risks"] and len(evidence["fields"]) == 33


def test_the_command_line_has_no_switch_for_the_quotations(tmp_path, monkeypatch, registry):
    """Since 14 December 2026: a run always writes the card of the schema file, also when a test left the switch on."""
    monkeypatch.setattr(sources, "Run", StoredRun)
    monkeypatch.setattr(sources, "registry", lambda run: registry)
    monkeypatch.setattr(paper, "text", paper_text)
    assert read.QUOTATIONS is True
    out = str(tmp_path / "without")
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, "--no-read", "--out", out, "--set-aside", "none"])
    with pytest.raises(SystemExit) as stop:
        command.main()
    built = json.load(open(os.path.join(out, GRANITE.replace("/", "__"), "card.json")))
    assert stop.value.code == 0 and read.QUOTATIONS is False and "risks" not in built and list(built) == list(card.SCHEMA["properties"])
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", GRANITE, "--no-read", "--out", str(tmp_path / "with"), "--quotations"])
    with pytest.raises(SystemExit) as stop:
        command.main()
    assert stop.value.code == 2 and not os.path.exists(str(tmp_path / "with"))                 # an option the program does not know


# ------------------------------------------------------------------ the name of the repository

@pytest.mark.parametrize("name,counts", [
    ("Phi-3-mini-128k-instruct", True), ("Yi-6B-Chat", True), ("Qwen2.5-0.5B-Instruct-CrashCourse-dropout", True),
    ("FinMatcha-3B-Instruct", True), ("deepseek-llm-7b-chat", True), ("ChatGLM3-6b", True),
    ("OpenChat-3.5", True), ("neural-chat-7b-v3-1", True),                    # the words anywhere in the name, as the page of instructions says
    ("Qwen2.5-7B", False), ("gemma-2-2b-it", False), ("FinMatcha-3B", False), ("wide_3b_sft_stage1", False),
])
def test_which_names_count_as_instruction_tuned(name, counts):
    assert bool(card.NAMED_INSTRUCT.search(name)) is counts


def test_a_name_with_instruct_or_chat_counts_as_instruction_tuned():
    alone = steps_of("x/Tiny-7B-Chat")                                        # the README states no step
    assert alone["value"] == ["instruction-tuned"] and alone["filled_by"] == "copied" and alone["key"] == "id (the name of the repository)"
    assert "'Chat'" in alone["from_the_name"]
    both = steps_of("x/Tiny-7B-Instruct", an(STEPS, ["aligned"]))
    assert both["value"] == ["instruction-tuned", "aligned"] and both["filled_by"] == "copied and read" and both["passages"]
    stated = steps_of("x/Tiny-7B-Instruct", an(STEPS, ["instruction-tuned"]))  # the README says it itself
    assert stated["value"] == ["instruction-tuned"] and stated["filled_by"] == "read" and "from_the_name" not in stated
    of_the_base = steps_of("x/Tiny-7B-Instruct", an(STEPS, ["distilled"], about="base"))
    assert of_the_base["value"] == ["instruction-tuned"] and of_the_base["about_a_base_model"]
    plain = steps_of("x/Tiny-7B")
    assert plain["value"] is None and plain["reason"] == "the README states none of the four adaptation steps for this model"


def test_the_name_does_not_fill_a_card_whose_readme_was_not_read():
    unread = steps_of("x/Tiny-7B-Instruct", why_unread="not read in this run")
    assert unread["value"] is None and unread["reason"] == "not read in this run"


# ------------------------------------------------------------------ the account of a code repository

@pytest.mark.parametrize("account,developers,own", [
    ("Qwen", {"qwen"}, True), ("QwenLM", {"qwen"}, True), ("MiniMax-AI", {"minimaxai"}, True), ("ibm-granite", {"ibmgranite", "ibm"}, True),
    ("google-deepmind", {"google"}, True),
    ("someone-else", {"qwen"}, False), ("Qwe", {"qwen"}, False), ("LMQwen", {"qwen"}, False),
    ("ai", {"ai"}, True), ("aixyz", {"ai"}, False),                           # a name of two characters has to be the whole account
])
def test_which_github_accounts_are_the_developers(account, developers, own):
    assert card.own_account(account, developers) is own


def test_a_repository_under_a_longer_account_of_the_developers_is_kept_and_a_cookbook_is_not():
    answers = [an(CODE, "https://github.com/QwenLM/Qwen2.5"), an(CODE, "https://github.com/QwenLM/Qwen-Cookbook"),
               an(CODE, "https://github.com/arcee-ai/mergekit")]
    entries, refused = card.from_readme({"id": "Qwen/Qwen2.5-7B"}, {"answers": answers, "refused": []}, None, {"qwen", "alibaba"}, BLOB)
    assert entries[CODE]["value"] == ["https://github.com/QwenLM/Qwen2.5"]
    assert [(r["answer"]["value"].rsplit("/", 1)[-1], r["reason"]) for r in refused] == [
        ("Qwen-Cookbook", "a cookbook, which is no code of the model"),
        ("mergekit", "not a repository under a GitHub account with the developers' name")]


# ------------------------------------------------------------------ a date with a sign for about

def test_a_sign_for_about_before_a_cutoff_date_is_read():
    assert read.date_of("~July 2024") == "2024-07" and read.date_of("∼ 2024") == "2024" and read.date_of("≈April 15, 2024") == "2024-04"
    assert read.date_of("July 2024") == "2024-07" and read.date_of("~soon") is None
    date, found, left_out = read.cutoff("~July 2024", "The training data reaches up to ~July 2024.", None)
    assert date == "2024-07" and found["bound"] == "~" and "July 2024" in found["words"] and left_out is None
    assert "bound" not in read.cutoff("July 2024", "Knowledge cutoff: July 2024.", None)[1]


# ------------------------------------------------------------------ after the review of the same day

@pytest.mark.five_fields
def test_granite_read_by_the_reader_without_quotations(build, model_says):
    """The whole way of a real run: the request has five fields, the reply goes through read.read_readme and its checks."""
    asked = model_says(*granite_reply())
    built, evidence, done = build(GRANITE, True)
    assert dict(built, record=None) == {k: v for k, v in dict(EXAMPLE, record=None).items() if k != "risks"} and done["incomplete"] is None
    assert len(asked) == 1 and RISKS not in asked[0]["user"] and "quotation" not in asked[0]["system"]
    not_asked = [r for r in evidence["refused"] if r["field"] == RISKS]
    assert not_asked and {r["reason"] for r in not_asked} == {"the field was not asked for"}
    assert evidence["fields"][STEPS]["filled_by"] == "read" and evidence["run"]["reading"]["status"] == "read"


def test_a_stored_run_does_not_write_into_the_folder_it_reads(tmp_path, monkeypatch, capsys, build):
    build(GRANITE)
    before = sorted(os.listdir(tmp_path))
    monkeypatch.setattr(sys, "argv", ["modelcards", "build", "--no-read", "--stored", str(tmp_path), "--out", str(tmp_path) + os.sep])
    with pytest.raises(SystemExit) as exit:
        command.main()
    assert exit.value.code == 2 and "another folder" in capsys.readouterr().err and sorted(os.listdir(tmp_path)) == before


def test_a_set_aside_model_reached_under_another_name_gets_no_card(tmp_path):
    run = StoredRun(str(tmp_path), aliases={"an-old-name/of-the-repository": GRANITE}, set_aside=[GRANITE])
    with pytest.raises(sources.SetAside, match="under the name of a model that is set aside"):
        sources.collect(run, "an-old-name/of-the-repository")


def test_a_stored_run_keeps_the_guard_and_what_the_earlier_run_found_missing(tmp_path, registry, build):
    gated = "google/recurrentgemma-2b"                                        # its config.json needs a login
    first, evidence, _ = build(gated)
    assert [d["status"][:13] for d in evidence["documents"] if d["name"] == "config.json"] == ["needs a login"]
    again = sources.Stored(str(tmp_path / "again"), str(tmp_path))
    rebuilt = card.build(gated, str(tmp_path / "again"), again, registry, read=False, text_of=paper_text)
    assert json.load(open(os.path.join(rebuilt["folder"], "card.json"))) == first
    assert first["specifications"]["context_length"] is None and first["specifications"]["architecture_type"] is None
    guarded = sources.Stored(str(tmp_path / "third"), str(tmp_path), set_aside=[gated])
    with pytest.raises(sources.SetAside):
        card.build(gated, str(tmp_path / "third"), guarded, registry, read=False, text_of=paper_text)
