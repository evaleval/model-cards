"""Whole cards, built from stored files: the folder, the evidence, the six fields with a read part, failures."""
import hashlib
import json
import os

import pytest

from conftest import GRANITE, SAMPLE_IDS, StoredRun, answer, paper_text, reading, stored_file
from modelcards import card, sources, web
from modelcards.card import CODE, CUTOFF, LANGS, READ, RISKS, SIZE, STEPS
from modelcards.card import FIELDS_WITH_RISKS as FIELDS          # these tests read the quotations too (conftest.py)
from test_v2_schema import EXAMPLE

NB, APERTUS, FINMATCHA = "NbAiLab/nb-llama-3.1-8B-sft", "swiss-ai/Apertus-8B-Instruct-2509", "xMaulana/FinMatcha-3B-Instruct"
NOTHING = reading()                                    # the README was read in full and gave no answer


def granite_answers():
    """What a reading of the Granite README has to give for the example of the specification."""
    languages = "English, German, Spanish, French, Japanese, Portuguese, Arabic, Czech, Italian, Korean, Dutch, and Chinese."
    quotes = EXAMPLE["risks"]["documented_qualifications"]
    return [answer(GRANITE, LANGS, EXAMPLE["specifications"]["languages"], languages),
            answer(GRANITE, STEPS, ["instruction-tuned"], "Granite-3.1-8B-Instruct is a 8B parameter long-context instruct model"),
            answer(GRANITE, STEPS, ["aligned"], quotes[1]["quotation"]),
            answer(GRANITE, CODE, EXAMPLE["links"]["code_repository"][0], "https://github.com/ibm-granite/granite-3.1-language-models")
            ] + [answer(GRANITE, RISKS, q["category"], q["quotation"]) for q in quotes]


def test_granite_reproduces_the_example_of_the_specification(build):
    built, evidence, done = build(GRANITE, reading(*granite_answers()))
    assert dict(built, record=None) == dict(EXAMPLE, record=None)
    assert built["record"] == {"schema_version": "2.1", "retrieved_timestamp": "2026-11-30T12:00:00Z", "registry_revision": "f84e8aec"}
    assert done["incomplete"] is None and done["model_id"] == GRANITE
    cutoff = evidence["fields"][CUTOFF]                # from the chat template, because the README states none
    assert cutoff["filled_by"] == "copied" and cutoff["line"] == "knowledge cutoff date: april 2024"
    assert cutoff["compared_with"] == ["ibm-granite/granite-3.1-8b-base"] and cutoff["note"] == "the README states no cutoff for this model"
    assert evidence["fields"][SIZE] == {"filled_by": None, "reason": "the README states no amount of training data for this model"}
    passage = evidence["fields"][RISKS]["passages"][0]
    assert passage["line_from"] == 320 and passage["quote"] == passage["quotation"] == EXAMPLE["risks"]["documented_qualifications"][0]["quotation"]
    assert passage["url"] == "https://huggingface.co/%s/blob/%s/README.md?code=true#L320-L320" % (GRANITE, EXAMPLE["identity"]["revision"])
    assert evidence["fields"][LANGS]["filled_by"] == "read" and evidence["refused"] == []


def test_the_folder_of_a_card(build):
    built, evidence, done = build(GRANITE)
    folder = done["folder"]
    assert os.path.basename(folder) == "ibm-granite__granite-3.1-8b-instruct"
    assert sorted(os.listdir(folder)) == ["calls", "card.json", "evidence.json", "sources"] and os.listdir(os.path.join(folder, "calls")) == []
    assert sorted(os.listdir(os.path.join(folder, "sources"))) == [
        "README.md", "base_model__ibm-granite__granite-3.1-8b-base.json", "config.json", "hub_record.json", "registry_manifest.json"]
    for name in ("hub_record.json", "config.json", "README.md"):                # byte for byte what was fetched
        assert open(os.path.join(folder, "sources", name), "rb").read() == open(stored_file(GRANITE, name), "rb").read()
    assert [f for section in built.values() for f in section] == [path.split(".")[1] for path in FIELDS]
    assert list(evidence["fields"]) == FIELDS and evidence["run"]["read"] is False and evidence["revision"] == built["identity"]["revision"]
    for path in FIELDS:
        value, entry = built[path.split(".")[0]][path.split(".")[1]], evidence["fields"][path]
        assert (value is None) == bool(entry.get("reason")) and (value is None) == (entry["filled_by"] is None), path
    for doc in evidence["documents"]:
        assert doc["status"] and doc["url"].startswith("https://")
        if doc["in_sources"]:
            assert hashlib.sha256(open(os.path.join(folder, "sources", doc["name"]), "rb").read()).hexdigest() == doc["sha256"]
    assert {d["name"]: d["in_sources"] for d in evidence["documents"]}["registry_canonical_models.parquet"] is False
    license_entry = evidence["fields"]["identity.license"]
    assert license_entry == {"filled_by": "copied", "document": "hub_record.json", "key": "cardData.license",
                             "url": "https://huggingface.co/api/models/" + GRANITE}


def test_without_reading_the_six_fields_stay_empty(build):
    built, evidence, done = build(GRANITE)
    for path in READ:
        assert built[path.split(".")[0]][path.split(".")[1]] is None and evidence["fields"][path]["reason"] == "not read in this run"
    assert done["incomplete"] is None
    assert evidence["fields"][CUTOFF]["chat_template"]["value"] == "2024-04"         # shown, and not on the card
    assert [d["status"] for d in evidence["documents"] if d["name"] == "README.md"] == ["fetched, not read in this run"]
    built, evidence, _ = build(NB)
    assert built["specifications"]["languages"] is None and evidence["fields"][LANGS]["metadata_codes"] == ["no", "nb", "nn", "en", "sv", "da"]


def test_every_sampled_model_gets_a_valid_card_or_a_reason(tmp_path, registry):
    run, cards, gone = StoredRun(str(tmp_path)), 0, []
    for repo_id in SAMPLE_IDS:
        try:
            done = card.build(repo_id, str(tmp_path), run, registry, read=False, text_of=paper_text)
        except sources.NoRecord as e:
            gone.append(str(e))
            continue
        cards += 1
        assert json.load(open(os.path.join(done["folder"], "card.json")))["identity"]["model_id"] == repo_id
    assert cards == 143 and gone == ["the repository needs a login (HTTP 401), so it is gone or private"] * 7
    assert len([d for d in os.listdir(tmp_path) if "__" in d]) == 143 and not [d for d in os.listdir(run.folder) if "__" in d]


def test_the_readme_states_the_cutoff_and_the_chat_template_is_not_used(build):
    """The chat template of this model carries the line of another developer, and its README states May 2024."""
    stated = answer(NB, CUTOFF, "2024-05", "- **Knowledge Cutoff**: May 2024.")
    built, evidence, _ = build(NB, reading(stated))
    assert built["training_context"]["data_cutoff"] == "2024-05"
    entry = evidence["fields"][CUTOFF]
    assert entry["filled_by"] == "read" and entry["passages"][0]["quote"] == "- **Knowledge Cutoff**: May 2024." and "chat_template" not in entry
    assert build(NB, reading(dict(stated, about="family")))[0]["training_context"]["data_cutoff"] == "2024-05"    # its own series
    built, evidence, _ = build(NB, reading(dict(stated, about="base")))               # a cutoff that is not the model's own
    assert built["training_context"]["data_cutoff"] is None
    assert evidence["fields"][CUTOFF]["reason"] == ("the README states no cutoff for this model. What it states about a base model "
                                                    "does not count. The README speaks of a cutoff, so the chat template does not count")
    assert evidence["fields"][CUTOFF]["chat_template"]["value"] == "2023-12"
    assert evidence["fields"][CUTOFF]["about_a_base_model"][0]["quote"] == "- **Knowledge Cutoff**: May 2024."
    refused = reading(refused=[{"field": CUTOFF, "reason": "the words are no date", "answer": {"field": CUTOFF, "value": "mid 2024"}}])
    built, evidence, _ = build(NB, refused)
    assert built["training_context"]["data_cutoff"] is None
    assert evidence["fields"][CUTOFF]["reason"] == ("the README states no cutoff for this model. 1 answer of the reading model failed a "
                                                    "check (see refused). The README speaks of a cutoff, so the chat template does not count")


def test_the_cutoff_of_the_chat_template(build):
    assert build(APERTUS, NOTHING)[0]["training_context"]["data_cutoff"] == "2024-04"       # the base model ships no chat template
    built, evidence, _ = build(FINMATCHA, NOTHING)                                           # a fine-tune that carries its base model's line
    assert built["training_context"]["data_cutoff"] is None
    assert evidence["fields"][CUTOFF]["reason"] == (
        "the README states no cutoff for this model, and the chat template of the base model meta-llama/Llama-3.2-3B-Instruct "
        "has the same cutoff line, so the line is not this model's own")
    assert "base_model__meta-llama__Llama-3.2-3B-Instruct.json" in os.listdir(os.path.join(build(FINMATCHA, NOTHING)[2]["folder"], "sources"))
    built, evidence, _ = build("yuchenxie/ArlowGPT-8B", NOTHING)                             # the base model's record cannot be had
    assert built["training_context"]["data_cutoff"] is None and "could not be compared with the base model" in evidence["fields"][CUTOFF]["reason"]
    assert [d["status"] for d in evidence["documents"] if d["name"].startswith("base_model__")] == ["needs a login (HTTP 401)"]
    built, evidence, _ = build("iFaz/llama32_3B_en_emo_2000_stp", NOTHING)                   # a declared base that Hugging Face does not list
    assert built["training_context"]["data_cutoff"] is None and "unsloth/llama-3.2-3b-instruct-bnb-4bit" in evidence["fields"][CUTOFF]["reason"]
    built, evidence, _ = build("CultriX/SeQwence-14Bv3", NOTHING)
    assert evidence["fields"][CUTOFF]["reason"] == "the README states no cutoff for this model, and the chat template names no cutoff"


def test_an_answer_about_the_models_own_series_fills_a_field(build):
    family = [dict(a, about="family") for a in granite_answers()]
    built, evidence, done = build(GRANITE, reading(*family))
    assert dict(built, record=None) == dict(EXAMPLE, record=None) and evidence["refused"] == [] and done["incomplete"] is None
    assert {p["about"] for path in (LANGS, STEPS, CODE, RISKS) for p in evidence["fields"][path]["passages"]} == {"family"}


def test_an_answer_about_a_base_model_never_fills_a_field(build):
    tokens = answer(GRANITE, SIZE, {"value": 12 * 10 ** 12, "unit": "tokens"}, "<td style=\"text-align:center; background-color: #DAE8FF; color: black;\">12T</td>")
    base = [dict(a, about="base") for a in granite_answers() + [tokens]]
    built, evidence, done = build(GRANITE, reading(*base))
    for path in (LANGS, SIZE, CODE, RISKS):
        entry = evidence["fields"][path]
        assert built[path.split(".")[0]][path.split(".")[1]] is None, path
        assert entry["reason"].endswith(". What it states about a base model does not count"), path
        assert entry["about_a_base_model"] and {p["about"] for p in entry["about_a_base_model"]} == {"base"}, path
    steps = evidence["fields"][STEPS]                                         # the name of the repository holds instruct, which counts
    assert built["training_context"]["adaptations"] == ["instruction-tuned"] and steps["filled_by"] == "copied"
    assert steps["key"] == "id (the name of the repository)" and "'instruct'" in steps["from_the_name"]
    assert {p["about"] for p in steps["about_a_base_model"]} == {"base"}       # what the README says of the base model stays in the evidence
    assert evidence["fields"][SIZE]["about_a_base_model"][0]["value"] == {"value": 12000000000000, "unit": "tokens"}
    assert built["training_context"]["data_cutoff"] == "2024-04"             # nothing speaks of a cutoff, so the chat template counts
    assert evidence["refused"] == [] and done["incomplete"] is None
    mixed = granite_answers() + [dict(tokens, about="base")]                  # the base model's amount next to the model's own answers
    built, evidence, _ = build(GRANITE, reading(*mixed))
    assert dict(built, record=None) == dict(EXAMPLE, record=None)
    assert evidence["fields"][SIZE]["reason"] == ("the README states no amount of training data for this model. What it states about "
                                                  "a base model does not count")


def test_a_code_repository_has_to_be_under_the_developers_name(build):
    link = lambda url: answer(GRANITE, CODE, url, "https://github.com/ibm-granite/granite-3.1-language-models")
    built, evidence, _ = build(GRANITE, reading(link("https://github.com/arcee-ai/mergekit"), link("https://github.com/IBM/granite"),
                                                link("https://github.com/ibm-granite/granite-3.1-language-models"),
                                                link("https://huggingface.co/ibm-granite"), link("https://github.com/ibm-granite")))
    assert built["links"]["code_repository"] == ["https://github.com/IBM/granite", "https://github.com/ibm-granite/granite-3.1-language-models"]
    assert [r["answer"]["value"] for r in evidence["refused"]] == [
        "https://github.com/arcee-ai/mergekit", "https://huggingface.co/ibm-granite", "https://github.com/ibm-granite"]
    assert {r["reason"] for r in evidence["refused"]} == {"not a repository under a GitHub account with the developers' name"}


def test_nothing_is_fetched_about_a_model_that_is_set_aside(build, tmp_path, registry):
    base, llama = "ibm-granite/granite-3.1-8b-base", "meta-llama/Llama-3.2-3B-Instruct"
    assert build(GRANITE, NOTHING)[0]["training_context"]["data_cutoff"] == "2024-04"
    built, evidence, _ = build(GRANITE, NOTHING, set_aside=[base.upper()])                    # in any case of letters
    assert built["training_context"]["data_cutoff"] is None
    assert evidence["fields"][CUTOFF]["reason"] == ("the README states no cutoff for this model, and the chat template names a cutoff, "
                                                    "but it could not be compared with the base model " + base)
    assert [d for d in evidence["documents"] if d["name"].startswith("base_model__")] == [
        {"name": "base_model__ibm-granite__granite-3.1-8b-base.json", "url": "https://huggingface.co/api/models/" + base,
         "status": sources.NOT_FETCHED, "in_sources": False}]
    run = StoredRun(str(tmp_path / "watched"), set_aside=[base])                              # the run never asks for it
    card.build(GRANITE, str(tmp_path / "watched"), run, registry, read=False, text_of=paper_text)
    with pytest.raises(sources.SetAside):                                                    # and the model gets no card itself
        card.build(base, str(tmp_path / "watched"), run, registry, read=False, text_of=paper_text)
    assert len(run.seen) == 3 and not [url for url in run.seen if base in url]              # its record, its config and its README
    # reached under an old name of a repository that is set aside: the record is not used and not kept
    built, evidence, done = build(GRANITE, NOTHING, aliases={base: llama}, set_aside=[llama])
    assert built["training_context"]["data_cutoff"] is None and "could not be compared" in evidence["fields"][CUTOFF]["reason"]
    assert [d["status"] for d in evidence["documents"] if d["name"].startswith("base_model__")] == [sources.FETCHED_BY_MISTAKE]
    assert not [name for name in os.listdir(os.path.join(done["folder"], "sources")) if name.startswith("base_model__")]


def test_a_quotation_is_on_the_card_without_markdown_marks_and_in_the_evidence_as_it_stands(build):
    gemma = "google/recurrentgemma-2b"
    raw = ["*   **Perpetuation of biases:** It's encouraged to perform continuous monitoring\n    (using evaluation metrics, human review) and "
           "the exploration of de-biasing\n    techniques during model training, fine-tuning, and other use cases.",
           "*   Guidelines are provided for responsible use with the model, see the\n        [Responsible Generative AI\n        "
           "Toolkit](https://ai.google.dev/gemma/responsible).",
           "Open-ended or highly complex tasks might be challenging."]
    built, evidence, _ = build(gemma, reading(answer(gemma, RISKS, "usage-condition", raw[0]), answer(gemma, RISKS, "safeguard", raw[1]),
                                              answer(gemma, RISKS, "limitation", raw[2])))
    assert built["risks"]["documented_qualifications"] == [
        {"category": "usage-condition", "quotation": "Perpetuation of biases: It's encouraged to perform continuous monitoring (using evaluation "
                                                     "metrics, human review) and the exploration of de-biasing techniques during model training, "
                                                     "fine-tuning, and other use cases.", "heading": "Ethical considerations and risks"},
        {"category": "safeguard", "quotation": "Guidelines are provided for responsible use with the model, see the Responsible Generative AI Toolkit.",
         "heading": "Ethical considerations and risks"},
        {"category": "limitation", "quotation": "Open-ended or highly complex tasks might be challenging.", "heading": "Known limitations"}]
    passages = evidence["fields"][RISKS]["passages"]
    assert [p["quote"] for p in passages] == raw                                  # the text as cut from the README
    assert [p["quotation"] for p in passages] == [q["quotation"] for q in built["risks"]["documented_qualifications"]]
    assert [p["heading"] for p in passages] == ["Ethical considerations and risks", "Ethical considerations and risks", "Known limitations"]
    assert (passages[0]["line_from"], passages[0]["line_to"]) == (232, 234) and passages[0]["url"].endswith("README.md?code=true#L232-L234")
    # only a qualification is shown without its marks: the passage of another field stays as it stands, also in the evidence
    step = "*   **Perpetuation of biases:** It's encouraged to perform continuous monitoring"
    assert "quotation" not in build(gemma, reading(answer(gemma, STEPS, ["aligned"], step)))[1]["fields"][STEPS]["passages"][0]


def test_a_paper_that_cannot_be_fetched_makes_the_card_incomplete(tmp_path, registry):
    """The card is written with links.tech_report as the rule gives it, and the build reports it as incomplete."""
    def without(*missing):
        def text_of(arxiv_id):
            if arxiv_id in missing:
                raise web.FetchError("HTTP 503 (https://arxiv.org/pdf/%s)" % arxiv_id)
            return paper_text(arxiv_id)
        return text_of

    def built(repo_id, text_of, **how):
        done = card.build(repo_id, str(tmp_path), StoredRun(str(tmp_path)), registry, text_of=text_of, **how)
        return json.load(open(os.path.join(done["folder"], "card.json"))), json.load(open(os.path.join(done["folder"], "evidence.json"))), done

    merge, own = "CultriX/SeQwence-14Bv3", "BSC-LT/salamandra-7b"
    made, evidence, done = built(merge, without("2311.03099"), read=False)
    assert made["links"]["tech_report"] is None and evidence["fields"]["links.tech_report"]["could_not_be_fetched"] == ["arxiv-2311.03099.txt"]
    assert done["incomplete"] == ("not every paper that the README names could be fetched: https://arxiv.org/abs/2311.03099 "
                                  "(HTTP 503 (https://arxiv.org/pdf/2311.03099))")
    assert [d["status"] for d in evidence["documents"] if d["name"].startswith("arxiv-")] == [
        "could not be fetched: HTTP 503 (https://arxiv.org/pdf/2311.03099)", "does not name the model"]
    # a paper that names the model is on the card, and the card is still incomplete while another one is missing
    made, evidence, done = built(own, without("2403.14009", "1803.09010"), read=False)
    assert made["links"]["tech_report"] == ["https://arxiv.org/abs/2502.08489"]
    assert done["incomplete"] == ("not every paper that the README names could be fetched: https://arxiv.org/abs/2403.14009 (HTTP 503 "
                                  "(https://arxiv.org/pdf/2403.14009)), https://arxiv.org/abs/1803.09010 (HTTP 503 (https://arxiv.org/pdf/1803.09010))")
    # with a README that was not read in full, both reasons are given
    cut = reading(status="read in part", problems=["the reply was cut off"])
    assert built(merge, without("2306.01708"), read=True, read_readme=cut)[2]["incomplete"] == (
        "the README was not read in full (read in part): the reply was cut off; not every paper that the README names could be fetched: "
        "https://arxiv.org/abs/2306.01708 (HTTP 503 (https://arxiv.org/pdf/2306.01708))")
    # what is no reason to build again: every paper was fetched, also where none names the model
    assert built(merge, without(), read=False)[2]["incomplete"] is None and built(own, without(), read=True, read_readme=NOTHING)[2]["incomplete"] is None


def test_languages_of_the_metadata_and_of_the_text_are_joined(build):
    said = answer(NB, LANGS, ["en", "fi", "nb"], "- **Knowledge Cutoff**: May 2024.")
    built, evidence, _ = build(NB, reading(said, dict(said, value=["sv", "multilingual"])))
    assert built["specifications"]["languages"] == ["no", "nb", "nn", "en", "sv", "da", "fi"]
    assert evidence["fields"][LANGS]["filled_by"] == "copied and read" and evidence["fields"][LANGS]["key"] == "cardData.language"
    assert [r["reason"] for r in evidence["refused"]] == ["names a value that is no code of ISO 639"]
    built, evidence, _ = build(NB, NOTHING)
    assert built["specifications"]["languages"] == ["no", "nb", "nn", "en", "sv", "da"] and evidence["fields"][LANGS]["filled_by"] == "copied"
    assert build("CultriX/SeQwence-14Bv3", NOTHING)[1]["fields"][LANGS]["reason"] == (
        "neither the metadata nor the text of the README names a language for this model")


def test_an_amount_is_taken_only_if_the_readme_states_one(build):
    amount = lambda value: answer(GRANITE, SIZE, {"value": value, "unit": "tokens"}, "Granite-3.1-8B-Instruct")
    assert build(GRANITE, reading(amount(5000)))[0]["training_context"]["training_data_size"] == {"value": 5000, "unit": "tokens"}
    assert build(GRANITE, reading(amount(5000), amount(5000)))[0]["training_context"]["training_data_size"] == {"value": 5000, "unit": "tokens"}
    built, evidence, _ = build(GRANITE, reading(amount(5000), amount(9000)))
    assert built["training_context"]["training_data_size"] is None
    assert evidence["fields"][SIZE]["reason"].startswith("the README states several values for this model, and no rule picks one")


@pytest.mark.parametrize("status", ["read in part", "not read"])
def test_a_readme_that_was_not_read_in_full_fills_no_field(build, status):
    built, evidence, done = build(GRANITE, reading(*granite_answers(), status=status, problems=["the reply was cut off"]))
    why = "the README was not read in full (%s): the reply was cut off" % status
    for path in READ:
        assert built[path.split(".")[0]][path.split(".")[1]] is None and evidence["fields"][path]["reason"] == why
    assert done["incomplete"] == why and evidence["run"]["reading"] == {"status": status, "problems": ["the reply was cut off"]}
    assert {r["reason"] for r in evidence["refused"]} == {"not used, because the README was not read in full"}
    assert built["identity"]["license"] == "apache-2.0"                              # the copied fields are not touched


def test_a_card_that_breaks_the_schema_is_not_written(tmp_path, registry):
    words = answer(NB, CUTOFF, "May 2024", "- **Knowledge Cutoff**: May 2024.")       # the passage's words in place of a date
    run = StoredRun(str(tmp_path))
    with pytest.raises(card.Invalid) as e:
        card.build(NB, str(tmp_path), run, registry, read=True, text_of=paper_text, read_readme=reading(words))
    assert "training_context.data_cutoff: 'May 2024' does not match" in str(e.value)
    assert not os.path.exists(os.path.join(tmp_path, "NbAiLab__nb-llama-3.1-8B-sft"))
    assert os.path.exists(os.path.join(run.folder, "NbAiLab__nb-llama-3.1-8B-sft", "card.json"))     # kept in the folder of the run
    card.build(GRANITE, str(tmp_path), run, registry, read=False, text_of=paper_text)
    off_the_list = reading(answer(GRANITE, STEPS, ["aligned", "quantized"], "Granite-3.1-8B-Instruct"))
    with pytest.raises(card.Invalid) as e:
        card.build(GRANITE, str(tmp_path), run, registry, read=True, text_of=paper_text, read_readme=off_the_list)
    assert "training_context.adaptations.2: 'quantized' is not one of" in str(e.value)        # after instruction-tuned (the name) and aligned
    # the card of the earlier build stays as it was
    assert json.load(open(os.path.join(tmp_path, "ibm-granite__granite-3.1-8b-instruct", "evidence.json")))["run"]["read"] is False


def test_a_field_without_source_and_without_reason_is_refused():
    built = json.loads(json.dumps(EXAMPLE))
    fields = {path: {"filled_by": "copied"} if built[path.split(".")[0]][path.split(".")[1]] is not None else {"reason": "x"} for path in FIELDS}
    card.check(built, fields)
    for broken in ({"filled_by": None}, {"filled_by": "copied", "reason": "x"}, {}):
        with pytest.raises(card.Invalid):
            card.check(built, dict(fields, **{"identity.license": broken}))
    with pytest.raises(card.Invalid):
        card.check(built, dict(fields, **{"links.tech_report": {"filled_by": None}}))


def test_a_gated_repository_gives_no_context_length(build):
    built, evidence, _ = build("google/recurrentgemma-2b")
    assert built["specifications"]["context_length"] is None and built["access_and_adoption"]["gated"] == "manual"
    assert evidence["fields"]["specifications.context_length"] == {"filled_by": None, "reason": "config.json needs a login (HTTP 401)"}
    config = [d for d in evidence["documents"] if d["name"] == "config.json"][0]
    assert config["status"] == "needs a login (HTTP 401)" and config["in_sources"] is False


def test_a_repository_without_readme_gets_a_card(build):
    built, evidence, done = build(GRANITE, NOTHING, without=[(GRANITE, "README.md")])
    why = "README.md is not there (HTTP 404)"
    for path in (LANGS, SIZE, STEPS, CODE, RISKS, "links.tech_report"):
        assert built[path.split(".")[0]][path.split(".")[1]] is None and evidence["fields"][path]["reason"] == why, path
    assert built["training_context"]["data_cutoff"] == "2024-04" and evidence["fields"][CUTOFF]["note"] == why
    assert built["identity"]["license"] == "apache-2.0" and done["incomplete"] is None       # the record still holds the metadata
    assert "README.md" not in os.listdir(os.path.join(done["folder"], "sources"))


def test_a_repository_that_is_gone_gets_no_card(tmp_path, registry):
    with pytest.raises(sources.NoRecord) as e:
        card.build("hotmailuser/FalconSlerp6-7B", str(tmp_path), StoredRun(str(tmp_path)), registry, read=False)
    assert str(e.value) == "the repository needs a login (HTTP 401), so it is gone or private"
    assert [d for d in os.listdir(tmp_path) if "__" in d] == []


def test_a_renamed_account_keeps_the_id_of_the_registry(build):
    old, new = "Spestly/Athena-1-3B", "aayanmishra-ml/Athena-1-3B"
    built, evidence, done = build(old, aliases={old: new})
    assert built["identity"]["model_id"] == old and built["identity"]["developed_by"] == "Spestly"
    assert evidence["fields"]["identity.model_id"]["note"] == "Hugging Face answers under the name " + new
    assert os.path.basename(done["folder"]) == "Spestly__Athena-1-3B" and evidence["requested_as"] == old
    assert evidence["documents"][1]["url"].startswith("https://huggingface.co/%s/resolve/" % new)
    assert build(new)[0]["identity"]["model_id"] == new
