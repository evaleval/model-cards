"""The second set of cards: the README card leads, and the paper of a model fills only what the README left empty.

No test reaches the reading model. Most tests give second.build a stand-in for second.read_paper (conftest.reading).
The tests of second.read_paper itself give it a reply through the stand-in for the call (the fixture model_says).
The papers are the stored texts of the test of 30 November (conftest.PAPERS), and every quotation below stands
in one of them word for word.
"""
import json
import os
import sys

import pytest

from conftest import GRANITE, answer, paper_text, reading
from modelcards import __main__ as command
from modelcards import card, llm, read, second
from modelcards.card import CODE, CUTOFF, LANGS, SIZE, STEPS
from modelcards.segment import segment, visible

pytestmark = pytest.mark.five_fields                      # as a run does by default: five fields and no quotations

EXAONE, PYTHIA = "LGAI-EXAONE/EXAONE-3.0-7.8B-Instruct", "EleutherAI/pythia-6.9b"
APERTUS, SALAMANDRA = "swiss-ai/Apertus-8B-Instruct-2509", "BSC-LT/salamandra-7b"
PAPER = {EXAONE: "2408.03541", PYTHIA: "2304.01373", APERTUS: "2509.14233", SALAMANDRA: "2502.08489"}
NOTHING = reading()                                       # read in full, and no answer
OUTCOMES = ("filled from the paper", "the paper states the same", "the paper states another value, not applied",
            "the paper states several values, not applied")
FILLED, SAME, OTHER, SEVERAL = OUTCOMES
REPOSITORY = "https://github.com/EleutherAI/pythia"                                        # in the paper of Pythia
TRAINED_ON = "We train all models for 299,892,736,000 ≈ 300B tokens,"
FIRST_ROUND = "In the first round, we trained the model with the six trillion (6T) tokens’ worth of data"      # in the paper of EXAONE 3.0
SECOND_ROUND = "the model with additional two trillion (2T) tokens focusing on higher language skills and expert domain knowledge."
CUTOFF_LINE = "- Knowledge cutoff: March 2024 (verify current information via search"      # in the paper of Apertus


def tokens(number):
    return {"value": number, "unit": "tokens"}


def stated(repo_id, field, value, quote, about="model"):
    """An answer as the reading of a paper gives it, with the place of `quote` in the stored text of the model's paper."""
    text = paper_text(PAPER[repo_id])[0]
    start = text.index(quote)
    lines = [text.count("\n", 0, start) + 1, text.count("\n", 0, start + len(quote)) + 1]
    return {"field": field, "value": value, "about": about, "passages": [{"from": 1, "to": 1, "line_from": lines[0], "line_to": lines[1], "quote": quote}]}


def papers_say(answers, **how):
    """A stand-in for second.read_paper that gives the paper of each model its answers: {repo id: [answers]}."""
    return lambda repo_id, text, lineage, log_dir: reading(*answers.get(repo_id, []), **how)(repo_id, text, lineage, log_dir)


def files_of(folder):
    """{path inside a folder: bytes} of every file in it."""
    return {os.path.relpath(os.path.join(root, name), folder): open(os.path.join(root, name), "rb").read()
            for root, _, names in os.walk(folder) for name in names}


def rows_of(result):
    return [(r["field"], r["readme"], r["paper"], r["outcome"]) for r in result["rows"]]


@pytest.fixture
def with_papers(tmp_path):
    """with_papers(read_paper) builds the second set from the README cards that the fixture build put into tmp_path.
    Returns (what second.build returned, a function that gives (card, evidence) of a model in the second set, the folder)."""
    def do(read_paper=NOTHING):
        out = str(tmp_path / "second")
        result = second.build(str(tmp_path), out, read_paper=read_paper)
        return result, lambda repo_id: tuple(json.load(open(os.path.join(out, repo_id.replace("/", "__"), name))) for name in ("card.json", "evidence.json")), out
    return do


# ------------------------------------------------------------------ the README leads

def test_a_paper_fills_an_empty_field(build, with_papers):
    readme_card, _, done = build(PYTHIA, NOTHING)
    assert readme_card["links"]["code_repository"] is None and readme_card["training_context"]["training_data_size"] is None
    before, asked = files_of(done["folder"]), []

    def read_paper(repo_id, text, lineage, log_dir):
        asked.append((repo_id, text, lineage, log_dir))
        os.makedirs(log_dir)                                                                         # the call stores its request there
        with open(os.path.join(log_dir, "request.json"), "w") as f:
            f.write("{}")
        return reading(stated(PYTHIA, CODE, REPOSITORY, REPOSITORY), stated(PYTHIA, SIZE, tokens(3 * 10 ** 11), TRAINED_ON, about="family"))(*asked[-1])

    result, of, out = with_papers(read_paper)
    made, _ = of(PYTHIA)
    assert made == dict(readme_card, links=dict(readme_card["links"], code_repository=[REPOSITORY]),           # the two fields, and nothing else
                        training_context=dict(readme_card["training_context"], training_data_size=tokens(3 * 10 ** 11)))
    assert asked == [(PYTHIA, paper_text(PAPER[PYTHIA])[0], [], os.path.join(out, "EleutherAI__pythia-6.9b", "calls", "arxiv-2304.01373"))]
    assert rows_of(result) == [(SIZE, None, tokens(3 * 10 ** 11), FILLED), (CODE, None, [REPOSITORY], FILLED)]
    assert result["cards"] == ["EleutherAI__pythia-6.9b"] and result["with_a_paper"] == 1 and result["not_read_in_full"] == [] and result["not_written"] == {}
    assert files_of(done["folder"]) == before                                                        # the README card is not touched
    assert sorted(os.listdir(out)) == ["EleutherAI__pythia-6.9b", "differences.json", "differences.md"]
    assert set(files_of(os.path.join(out, "EleutherAI__pythia-6.9b"))) - set(before) == {os.path.join("calls", "arxiv-2304.01373", "request.json")}
    assert json.load(open(os.path.join(out, "differences.json"))) == result


def test_the_new_card_validates_and_its_evidence_names_the_paper(build, with_papers):
    _, readme_evidence, done = build(PYTHIA, NOTHING)
    _, of, out = with_papers(papers_say({PYTHIA: [stated(PYTHIA, CODE, REPOSITORY, REPOSITORY)]}))
    made, evidence = of(PYTHIA)
    card.check(made, evidence["fields"])                                                             # raises if the card is not valid
    address = "https://arxiv.org/abs/2304.01373"
    assert evidence["fields"][CODE] == {
        "filled_by": "read", "document": "arxiv-2304.01373.txt", "url": address,
        "passages": [{"from": 1, "to": 1, "line_from": 634, "line_to": 634, "quote": REPOSITORY, "document": "arxiv-2304.01373.txt",
                      "about": "model", "value": REPOSITORY, "url": address}],
        "on_the_readme_card": {"filled_by": None, "reason": "the README gives no GitHub repository of the developers as the code for this model"}}
    assert open(os.path.join(out, "EleutherAI__pythia-6.9b", "sources", "arxiv-2304.01373.txt")).read().split("\n")[633] == REPOSITORY
    kept = {path: entry for path, entry in evidence["fields"].items() if path != CODE}               # every other field as it was
    assert kept == {path: entry for path, entry in readme_evidence["fields"].items() if path != CODE}
    assert evidence["run"] == dict(readme_evidence["run"], second_source={
        "papers": [{"document": "arxiv-2304.01373.txt", "status": "read", "problems": []}], "refused": []})
    assert {k: v for k, v in evidence.items() if k not in ("fields", "run")} == {k: v for k, v in readme_evidence.items() if k not in ("fields", "run")}
    assert files_of(os.path.join(out, "EleutherAI__pythia-6.9b")).keys() == files_of(done["folder"]).keys()


def test_a_value_of_the_readme_card_is_never_changed(build, with_papers):
    """The README states 8T tokens, the metadata two languages, and the name of the repository holds Instruct."""
    in_readme = answer(EXAONE, SIZE, tokens(8 * 10 ** 12), "The model was pre-trained with 8T curated tokens")
    readme_card, readme_evidence, _ = build(EXAONE, reading(in_readme))
    assert readme_card["training_context"] == {"training_data": None, "training_data_size": tokens(8 * 10 ** 12), "data_cutoff": None,
                                               "adaptations": ["instruction-tuned"]}
    result, of, out = with_papers(papers_say({EXAONE: [
        stated(EXAONE, SIZE, tokens(6 * 10 ** 12), FIRST_ROUND),
        stated(EXAONE, LANGS, ["ko", "en"], "model to support two languages: English and Korean."),
        stated(EXAONE, STEPS, ["instruction-tuned", "aligned"], "supervised fine-tuning (SFT) [42] and direct preference optimization (DPO) [32].",
               about="family")]}))
    made, evidence = of(EXAONE)
    assert made == readme_card and evidence["fields"] == readme_evidence["fields"]                   # also not added to: aligned is not on the card
    assert rows_of(result) == [(LANGS, ["en", "ko"], ["ko", "en"], SAME), (SIZE, tokens(8 * 10 ** 12), tokens(6 * 10 ** 12), OTHER),
                               (STEPS, ["instruction-tuned"], ["instruction-tuned", "aligned"], OTHER)]
    said = result["rows"][1]["passages"][0]                                                          # the row keeps what the paper says, and where
    assert (said["quote"], said["line_from"], said["document"]) == (FIRST_ROUND, 215, "arxiv-2408.03541.txt") and said["url"].endswith("/abs/2408.03541")
    assert "| %s | training_data_size | 8,000,000,000,000 tokens | 6,000,000,000,000 tokens | %s |" % (EXAONE, OTHER) \
        in open(os.path.join(out, "differences.md")).read()


def test_a_cutoff_of_the_chat_template_counts_as_a_value_of_the_readme_card(build, with_papers):
    readme_card, readme_evidence, _ = build(APERTUS, NOTHING)
    assert readme_card["training_context"]["data_cutoff"] == "2024-04" and readme_evidence["fields"][CUTOFF]["filled_by"] == "copied"
    result, of, _ = with_papers(papers_say({APERTUS: [stated(APERTUS, CUTOFF, "2024-03", CUTOFF_LINE)]}))
    made, evidence = of(APERTUS)
    assert made == readme_card and evidence["fields"][CUTOFF] == readme_evidence["fields"][CUTOFF]
    assert rows_of(result) == [(CUTOFF, "2024-04", "2024-03", OTHER)]


def test_an_answer_about_a_base_model_fills_nothing(build, with_papers, tmp_path):
    """The paper of Apertus states what the base model was trained on (15T tokens) and what the tuning added (3.8 million
    examples). The card is for the tuned model."""
    readme_card, readme_evidence, _ = build(APERTUS, NOTHING)
    assert readme_card["lineage"]["base_models"] == [{"id": "swiss-ai/Apertus-8B-2509", "relationship": "finetune"}]
    of_the_base = stated(APERTUS, SIZE, tokens(15 * 10 ** 12), "We train the model on 15T tokens", about="base")
    result, of, _ = with_papers(papers_say({APERTUS: [of_the_base]}))
    made, evidence = of(APERTUS)
    assert made == readme_card and made["training_context"]["training_data_size"] is None
    assert evidence["fields"] == readme_evidence["fields"] and result["rows"] == []                  # and it is no row of the differences
    # next to an answer about the model itself, it stays in the evidence of the field with its label
    own = stated(APERTUS, SIZE, {"value": 3800000, "unit": "examples"}, "comprises approximately 3.8 million examples", about="family")
    result = second.build(str(tmp_path), str(tmp_path / "both"), read_paper=papers_say({APERTUS: [of_the_base, own]}))
    assert rows_of(result) == [(SIZE, None, {"value": 3800000, "unit": "examples"}, FILLED)]
    entry = json.load(open(tmp_path / "both" / "swiss-ai__Apertus-8B-Instruct-2509" / "evidence.json"))["fields"][SIZE]
    assert [(p["about"], p["value"], p["line_from"]) for p in entry["passages"]] == [("family", {"value": 3800000, "unit": "examples"}, 2605)]
    assert [(p["about"], p["value"], p["line_from"], p["document"], p["url"]) for p in entry["about_a_base_model"]] == [
        ("base", tokens(15 * 10 ** 12), 2006, "arxiv-2509.14233.txt", "https://arxiv.org/abs/2509.14233")]


def test_two_different_amounts_fill_nothing(build, with_papers):
    """The paper of EXAONE 3.0 states two rounds of training, 6T and 2T tokens. Code does not add them up."""
    readme_card, readme_evidence, _ = build(EXAONE, NOTHING)
    assert readme_card["training_context"]["training_data_size"] is None
    result, of, out = with_papers(papers_say({EXAONE: [stated(EXAONE, SIZE, tokens(6 * 10 ** 12), FIRST_ROUND),
                                                       stated(EXAONE, SIZE, tokens(2 * 10 ** 12), SECOND_ROUND)]}))
    made, evidence = of(EXAONE)
    assert made == readme_card and evidence["fields"] == readme_evidence["fields"]
    assert rows_of(result) == [(SIZE, None, [tokens(2 * 10 ** 12), tokens(6 * 10 ** 12)], SEVERAL)]
    assert "| %s | training_data_size | empty | 2,000,000,000,000 tokens and 6,000,000,000,000 tokens | %s |" % (EXAONE, SEVERAL) \
        in open(os.path.join(out, "differences.md")).read()


def test_a_card_without_a_paper_is_copied_unchanged(build, with_papers):
    readme_card, readme_evidence, done = build(GRANITE, NOTHING)
    assert readme_card["links"]["tech_report"] is None

    def read_paper(*asked):
        raise AssertionError("a paper was read for a card that has none")

    result, of, out = with_papers(read_paper)
    assert files_of(os.path.join(out, os.path.basename(done["folder"]))) == files_of(done["folder"])     # byte for byte
    assert "second_source" not in of(GRANITE)[1]["run"] and of(GRANITE) == (readme_card, readme_evidence)
    assert result == {"cards": ["ibm-granite__granite-3.1-8b-instruct"], "with_a_paper": 0, "not_read_in_full": [], "not_written": {}, "rows": []}


@pytest.mark.parametrize("status,problem", [("read in part", "the reply was cut off before its closing line"),
                                            ("not read", "the call to the reading model failed: HTTP 503: no provider")])
def test_a_reply_that_is_not_read_in_full_fills_nothing(build, with_papers, status, problem):
    readme_card, readme_evidence, _ = build(PYTHIA, NOTHING)
    result, of, out = with_papers(papers_say({PYTHIA: [stated(PYTHIA, CODE, REPOSITORY, REPOSITORY)]}, status=status, problems=[problem]))
    made, evidence = of(PYTHIA)
    assert made == readme_card and evidence["fields"] == readme_evidence["fields"] and result["rows"] == []
    source = evidence["run"]["second_source"]
    assert source["papers"] == [{"document": "arxiv-2304.01373.txt", "status": status, "problems": [problem]}]
    assert [(r["field"], r["reason"], r["answer"]["value"]) for r in source["refused"]] == [(CODE, "not used, because a paper of this card was not read in full", REPOSITORY)]
    assert result["not_read_in_full"] == ["EleutherAI__pythia-6.9b, arxiv-2304.01373.txt (%s)" % problem]
    assert "Papers that were not read in full, so that no paper fills a field of their card: EleutherAI__pythia-6.9b, arxiv-2304.01373.txt (%s)." % problem \
        in open(os.path.join(out, "differences.md")).read()


def test_the_rules_for_a_readme_hold_for_a_paper(build, with_papers):
    """A code repository needs the developers' account, and a language needs a code of ISO 639."""
    readme_card, readme_evidence, _ = build(SALAMANDRA, NOTHING)
    elsewhere = "https://github.com/langtech-bsc/salamandra"                    # the developers' code, under a name the rule does not know
    no_code = stated(SALAMANDRA, LANGS, ["ca", "valencian"], "Spanish languages, including Spanish, Catalan, Basque, Galician and Occitan")
    result, of, _ = with_papers(papers_say({SALAMANDRA: [stated(SALAMANDRA, CODE, elsewhere, elsewhere), no_code]}))
    made, evidence = of(SALAMANDRA)
    assert made == readme_card and made["links"]["code_repository"] is None and result["rows"] == []
    assert [(r["field"], r["reason"], r["answer"]["passages"][0]["document"]) for r in evidence["run"]["second_source"]["refused"]] == [
        (CODE, "not a repository under a GitHub account with the developers' name", "arxiv-2502.08489.txt"),
        (LANGS, "names a value that is no code of ISO 639", "arxiv-2502.08489.txt")]
    assert evidence["refused"] == readme_evidence["refused"] == []              # the list of the README reading is not added to


def test_the_metadata_and_the_name_are_no_statements_of_a_paper(build, with_papers):
    """Both are on the README card already. A row says what the text of the paper states, and nothing else."""
    assert len(build(SALAMANDRA, NOTHING)[0]["specifications"]["languages"]) == 33              # from the metadata of the README
    assert build(APERTUS, NOTHING)[0]["training_context"]["adaptations"] == ["instruction-tuned"]   # from the name of the repository
    five = stated(SALAMANDRA, LANGS, ["es", "ca", "eu", "gl", "oc"], "Spanish languages, including Spanish, Catalan, Basque, Galician and Occitan")
    aligned = stated(APERTUS, STEPS, ["aligned"], "we optimize the SFT model for responses that balance multiple qualitative criteria", about="family")
    result, _, _ = with_papers(papers_say({SALAMANDRA: [five], APERTUS: [aligned]}))
    assert [(r["field"], r["paper"], r["outcome"]) for r in result["rows"]] == [(LANGS, ["es", "ca", "eu", "gl", "oc"], OTHER), (STEPS, ["aligned"], OTHER)]


def test_the_papers_of_a_card_are_read_one_by_one_and_count_together(build, tmp_path):
    """A card with two papers, made here by putting a second paper on a card of the test data."""
    _, _, done = build(PYTHIA, NOTHING)
    evidence = json.load(open(os.path.join(done["folder"], "evidence.json")))
    evidence["fields"]["links.tech_report"]["papers"].append({"arxiv_id": "2408.03541", "url": "https://arxiv.org/abs/2408.03541"})
    with open(os.path.join(done["folder"], "evidence.json"), "w") as f:
        json.dump(evidence, f)
    with open(os.path.join(done["folder"], "sources", "arxiv-2408.03541.txt"), "w") as f:
        f.write(paper_text("2408.03541")[0])
    first = [stated(PYTHIA, CODE, REPOSITORY, REPOSITORY), stated(PYTHIA, SIZE, tokens(3 * 10 ** 11), TRAINED_ON)]
    other = [stated(EXAONE, SIZE, tokens(6 * 10 ** 12), FIRST_ROUND)]

    def read_paper(status):
        def one(repo_id, text, lineage, log_dir):
            is_first = os.path.basename(log_dir) == "arxiv-2304.01373"
            assert text == paper_text("2304.01373" if is_first else "2408.03541")[0]
            return reading(*(first if is_first else other), status="read" if is_first else status)(repo_id, text, lineage, log_dir)
        return one

    result = second.build(str(tmp_path), str(tmp_path / "second"), read_paper=read_paper("read"))
    assert rows_of(result) == [(SIZE, None, [tokens(3 * 10 ** 11), tokens(6 * 10 ** 12)], SEVERAL), (CODE, None, [REPOSITORY], FILLED)]
    assert [p["document"] for p in result["rows"][0]["passages"]] == ["arxiv-2304.01373.txt", "arxiv-2408.03541.txt"]
    assert [p["url"] for p in result["rows"][0]["passages"]] == ["https://arxiv.org/abs/2304.01373", "https://arxiv.org/abs/2408.03541"]
    # one of the two replies is cut off: the papers fill nothing, as a README that was not read in full fills nothing
    result = second.build(str(tmp_path), str(tmp_path / "second-cut-off"), read_paper=read_paper("read in part"))
    assert result["rows"] == [] and result["not_read_in_full"] == ["EleutherAI__pythia-6.9b, arxiv-2408.03541.txt (read in part)"]
    assert json.load(open(tmp_path / "second-cut-off" / "EleutherAI__pythia-6.9b" / "card.json"))["links"]["code_repository"] is None


def test_a_card_that_does_not_validate_is_not_written_and_is_listed(build, with_papers):
    build(PYTHIA, NOTHING)
    build(EXAONE, NOTHING)
    words = stated(PYTHIA, CUTOFF, "April 2024", TRAINED_ON)                    # the words of a date in place of a date, which read.py never gives
    result, of, out = with_papers(papers_say({PYTHIA: [words], EXAONE: [stated(EXAONE, SIZE, tokens(6 * 10 ** 12), FIRST_ROUND)]}))
    assert result["cards"] == ["LGAI-EXAONE__EXAONE-3.0-7.8B-Instruct"] and list(result["not_written"]) == ["EleutherAI__pythia-6.9b"]
    assert "training_context.data_cutoff: 'April 2024' does not match" in result["not_written"]["EleutherAI__pythia-6.9b"]
    assert sorted(os.listdir(out)) == ["LGAI-EXAONE__EXAONE-3.0-7.8B-Instruct", "differences.json", "differences.md"]
    assert [r["model"] for r in result["rows"]] == [EXAONE]                     # no row of the card that was not written
    assert "Cards that did not validate and were not written: EleutherAI__pythia-6.9b (the card does not validate. training_context.data_cutoff" in \
        open(os.path.join(out, "differences.md")).read()


def test_no_paper_is_read_for_a_readme_card_that_is_not_valid(build, with_papers):
    """Such as a card of 3 December 2026, which has the schema of that day: gated is no there, and none since 14 December."""
    readme_card, _, done = build(PYTHIA, NOTHING)
    assert readme_card["access_and_adoption"]["gated"] == "none"
    with open(os.path.join(done["folder"], "card.json"), "w") as f:
        json.dump(dict(readme_card, access_and_adoption=dict(readme_card["access_and_adoption"], gated="no")), f)

    def read_paper(*asked):
        raise AssertionError("a paper was read for a card that cannot be written")

    result, _, out = with_papers(read_paper)
    assert result["cards"] == [] and list(result["not_written"]) == ["EleutherAI__pythia-6.9b"] and result["rows"] == []
    assert "access_and_adoption.gated: 'no' is not one of" in result["not_written"]["EleutherAI__pythia-6.9b"]
    assert sorted(os.listdir(out)) == ["differences.json", "differences.md"]


def where(repo_id, quote):
    """The last column of differences.md: the stored text of the paper, the line, and the words."""
    text = paper_text(PAPER[repo_id])[0]
    return "arxiv-%s.txt, line %d: %s" % (PAPER[repo_id], text.count("\n", 0, text.index(quote)) + 1, " ".join(quote.split()).replace("|", "/")[:160])


def test_a_card_whose_readme_was_not_read_is_copied_unchanged(build, with_papers):
    readme_card, readme_evidence, _ = build(PYTHIA)                           # built like with --no-read: every read field is empty
    assert readme_evidence["run"]["reading"] is None and readme_card["links"]["tech_report"]
    asked = []
    result, of, out = with_papers(lambda *a: asked.append(a) or NOTHING(*a))
    assert asked == [] and of(PYTHIA) == (readme_card, readme_evidence) and result["with_a_paper"] == 0 and result["rows"] == []


def test_the_base_models_of_the_card_are_named_to_the_reading(build, with_papers):
    build(APERTUS, NOTHING)
    seen = []
    with_papers(lambda repo_id, text, lineage, log_dir: seen.append((repo_id, lineage)) or NOTHING(repo_id, text, lineage, log_dir))
    assert seen == [(APERTUS, [{"id": "swiss-ai/Apertus-8B-2509", "relationship": "finetune"}])]


def test_the_page_of_differences_has_the_rows(build, with_papers):
    for repo_id in (PYTHIA, EXAONE, APERTUS, GRANITE):
        build(repo_id, NOTHING)
    result, _, out = with_papers(papers_say({
        PYTHIA: [stated(PYTHIA, CODE, REPOSITORY, REPOSITORY), stated(PYTHIA, LANGS, ["en"], "a curated collection of English language datasets")],
        EXAONE: [stated(EXAONE, SIZE, tokens(6 * 10 ** 12), FIRST_ROUND), stated(EXAONE, SIZE, tokens(2 * 10 ** 12), SECOND_ROUND)],
        APERTUS: [stated(APERTUS, CUTOFF, "2024-03", CUTOFF_LINE)]}))
    assert open(os.path.join(out, "differences.md")).read().split("\n") == [
        "# What the papers state, next to the cards built from the READMEs", "",
        "4 cards, 3 of them with a paper on the card. The README leads: a value of the README card is never changed, and a field that is "
        "empty there is filled if the papers state it for the model or its series.", "",
        "| Outcome | Rows |", "|---|---|", "| filled from the paper | 1 |", "| the paper states the same | 1 |",
        "| the paper states another value, not applied | 1 |", "| the paper states several values, not applied | 1 |", "",
        "| Model | Field | README card | The paper states | Outcome | Where the paper says it |", "|---|---|---|---|---|---|",
        "| EleutherAI/pythia-6.9b | languages | en | en | the paper states the same | " + where(PYTHIA, "a curated collection of English language datasets") + " |",
        "| EleutherAI/pythia-6.9b | code_repository | empty | https://github.com/EleutherAI/pythia | filled from the paper | " + where(PYTHIA, REPOSITORY) + " |",
        "| LGAI-EXAONE/EXAONE-3.0-7.8B-Instruct | training_data_size | empty | 2,000,000,000,000 tokens and 6,000,000,000,000 tokens | "
        "the paper states several values, not applied | " + where(EXAONE, FIRST_ROUND) + " |",
        "| swiss-ai/Apertus-8B-Instruct-2509 | data_cutoff | 2024-04 | 2024-03 | the paper states another value, not applied | " + where(APERTUS, CUTOFF_LINE) + " |", "",
        "Papers that were not read in full, so that no paper fills a field of their card: none.", "",
        "Cards that did not validate and were not written: none.", ""]
    assert len(result["cards"]) == 4 and result["with_a_paper"] == 3 and len(result["rows"]) == 4
    assert {r["outcome"] for r in result["rows"]} == set(OUTCOMES) == set(second.OUTCOMES)


def test_the_out_folder_has_to_be_new(build, tmp_path):
    build(GRANITE, NOTHING)
    before = files_of(str(tmp_path))
    with pytest.raises(FileExistsError):
        second.build(str(tmp_path), str(tmp_path), read_paper=NOTHING)          # not into the folder of the README cards
    assert files_of(str(tmp_path)) == before


# ------------------------------------------------------------------ the reading of a paper

def test_the_list_of_references_is_not_shown_and_what_follows_it_is():
    """The paper of OLMo 2 has its list of references on pages 38 to 47 and an appendix behind it, up to page 58."""
    text = paper_text("2501.00656")[0]
    vis = second.passages(text)
    heading = next(n for n, s in vis.items() if s.shown == "References")
    assert (len(vis), heading, vis[heading].kind, vis[heading].page) == (3481, 2748, "heading", 38)
    assert [(s.page, s.shown) for s in list(vis.values())[heading:heading + 3]] == [(47, "47"), (48, "A"), (48, "OLMo 2 Evaluation Framework 35")]
    assert {s.page for s in vis.values()} == set(range(1, 39)) | set(range(47, 59))
    assert not [s for s in vis.values() if "arXiv preprint arXiv" in s.shown and s.page in range(38, 48)]
    assert max(s.page for s in visible(segment(text, "pdftext")).values()) == 38      # the splitter of the old pipeline hides the appendix too
    for n, s in vis.items():                                                         # a passage is a place in the stored text
        assert s.n == n and text[s.start:s.end].strip() == text[s.start:s.end] and s.start < s.end
    # small capitals that pdftotext splits, and a list at the very end of a paper
    apertus = second.passages(paper_text("2509.14233")[0])
    assert [(s.kind, s.page) for s in apertus.values() if s.shown == "R EFERENCES"] == [("heading", 59)]
    assert not [s for s in apertus.values() if s.page in range(60, 78)] and max(s.page for s in apertus.values()) == 119
    exaone = second.passages(paper_text("2408.03541")[0])
    assert [(s.page, s.shown) for s in list(exaone.values())[-2:]] == [(21, "References"), (25, "25")]


def test_what_the_reading_model_is_told_for_a_paper(model_says, monkeypatch, tmp_path):
    for_a_readme = [text.replace("README", "paper") for text in read.told("system")]
    told = second.SYSTEM.split("\n\n")
    assert told == for_a_readme[:3] + [second.ON_PAPERS] + for_a_readme[3:] and "README" not in second.SYSTEM
    assert "A paper usually speaks of several models" in told[3] and told[4].startswith("Answer with one line of JSON per fact")
    monkeypatch.setattr(read, "QUOTATIONS", True)                              # also with the quotations switched on, a paper is read for five fields
    asked = model_says()
    text = paper_text(PAPER[APERTUS])[0]
    got = second.read_paper(APERTUS, text, [{"id": "swiss-ai/Apertus-8B-2509", "relationship": "finetune"}], str(tmp_path / "arxiv-2509.14233"))
    assert got["status"] == "read" and got["answers"] == got["refused"] == got["problems"] == [] and len(asked) == 1
    assert asked[0]["system"] == second.SYSTEM and asked[0]["log_dir"] == str(tmp_path / "arxiv-2509.14233")
    shown, task = asked[0]["user"].split("\nEND OF PAPER\n\n")
    assert shown.startswith("PAPER\n[1] ") and shown.count("\n") == len(second.passages(text)) == got["call"]["passages"] == 4843
    head, fields = task.split("\n\nFields:\n")
    assert head == ("TASK\nRequest id: %s\nThe card is for the model in the Hugging Face repository %s. The text above is a paper that the README "
                    "of that repository names and that names the model.\nHugging Face lists it as built from: swiss-ai/Apertus-8B-2509 (finetune)."
                    % (got["call"]["request_id"], APERTUS))
    assert [line.split(":")[0] for line in fields.split("\n")] == ["- " + path for path in second.FIVE] and "README" not in fields
    assert fields.split("\n")[0] == "- %s: %s" % (LANGS, read.told(LANGS)[0].replace("README", "paper"))
    assert got["call"]["stored_in"] == "calls/arxiv-2509.14233" and got["call"]["characters_of_the_paper"] == len(text) > got["call"]["characters_sent"]
    # and an answer for the quotations, which nobody asked for, is refused
    model_says({"field": read.RISKS, "from": 3, "to": 3, "starts": second.passages(text)[3].shown[:20], "about": "model", "value": "limitation"})
    got = second.read_paper(APERTUS, text, [], str(tmp_path / "arxiv-2509.14233"))
    assert got["answers"] == [] and [(r["field"], r["reason"]) for r in got["refused"]] == [(read.RISKS, "the field was not asked for")]


def test_the_reply_for_a_paper_is_checked_like_the_reply_for_a_readme(model_says, monkeypatch, tmp_path):
    text = paper_text(PAPER[PYTHIA])[0]
    vis = second.passages(text)
    link = next(n for n, s in vis.items() if REPOSITORY in s.shown)
    amount = next(n for n, s in vis.items() if s.shown.startswith("We train all models for"))
    reply = [{"field": CODE, "from": link, "to": link, "starts": vis[link].shown[:25], "about": "model", "value": REPOSITORY},
             {"field": SIZE, "from": amount, "to": amount, "starts": "We train all models for", "about": "family", "value": {"amount": "300B", "unit": "tokens"}},
             {"field": CUTOFF, "from": amount, "to": amount, "starts": "We train all models for", "about": "model", "value": "April 2024"}]
    model_says(*reply)
    got = second.read_paper(PYTHIA, text, [], str(tmp_path / "arxiv-2304.01373"))
    assert got["status"] == "read" and got["problems"] == []
    assert [(a["field"], a["value"], a["about"]) for a in got["answers"]] == [(SIZE, tokens(3 * 10 ** 11), "family"), (CODE, REPOSITORY, "model")]
    stated_in = got["answers"][0]["passages"][0]
    assert (stated_in["line_from"], stated_in["line_to"], stated_in["words"], stated_in["bound"]) == (549, 551, "300B", "≈")
    assert stated_in["quote"] == text[vis[amount].start:vis[amount].end] and stated_in["quote"].startswith(TRAINED_ON)
    assert got["answers"][1]["passages"][0]["line_to"] == 634
    assert [(r["field"], r["reason"]) for r in got["refused"]] == [(CUTOFF, "the words of the date do not stand in the passage")]
    assert got["call"]["finish"] == "stop" and got["call"]["prompt_tokens"] == 100
    # a reply that is cut off, a line that cannot be read, a reply to another request, a call that fails
    model_says(*reply, done=False)
    got = second.read_paper(PYTHIA, text, [], str(tmp_path / "x"))
    assert (got["status"], got["problems"]) == ("read in part", ["the reply was cut off before its closing line"]) and len(got["answers"]) == 2
    model_says(*reply, "not a line of JSON")
    got = second.read_paper(PYTHIA, text, [], str(tmp_path / "x"))
    assert (got["status"], got["problems"]) == ("read in part", ["1 lines of the reply could not be read"])
    model_says(*reply, request="0000aaaa")
    got = second.read_paper(PYTHIA, text, [], str(tmp_path / "x"))
    assert (got["status"], got["answers"]) == ("not read", []) and got["problems"] == ["the reply does not carry the id of its request, so it was not used"]
    model_says(error="HTTP 503: no provider")
    got = second.read_paper(PYTHIA, text, [], str(tmp_path / "x"))
    assert (got["status"], got["problems"]) == ("not read", ["the call to the reading model failed: HTTP 503: no provider"])

    def limit(system, user, log_dir, max_tokens=0):
        raise llm.SpendingLimit("spending limit of 5.00 USD for one run reached (MODELCARDS_MAX_USD)")
    monkeypatch.setattr(llm, "call", limit)
    with pytest.raises(llm.SpendingLimit):                                     # the build ends, as a run of the pipeline does
        second.read_paper(PYTHIA, text, [], str(tmp_path / "x"))


def test_the_whole_way_with_a_reply_of_the_reading_model(build, model_says, tmp_path):
    """second.build with second.read_paper itself. The reply comes from the stand-in for the call."""
    build(PYTHIA, NOTHING)
    vis = second.passages(paper_text(PAPER[PYTHIA])[0])
    link = next(n for n, s in vis.items() if REPOSITORY in s.shown)
    asked = model_says({"field": CODE, "from": link, "to": link, "starts": vis[link].shown[:25], "about": "model", "value": REPOSITORY})
    result = second.build(str(tmp_path), str(tmp_path / "second"))
    folder = tmp_path / "second" / "EleutherAI__pythia-6.9b"
    made, evidence = json.load(open(folder / "card.json")), json.load(open(folder / "evidence.json"))
    assert made["links"]["code_repository"] == [REPOSITORY] and [r["outcome"] for r in result["rows"]] == [FILLED]
    assert len(asked) == 1 and asked[0]["log_dir"] == str(folder / "calls" / "arxiv-2304.01373") and "repository %s." % PYTHIA in asked[0]["user"]
    passage = evidence["fields"][CODE]["passages"][0]
    assert (passage["from"], passage["line_from"], passage["line_to"], passage["document"]) == (link, 633, 634, "arxiv-2304.01373.txt")
    assert passage["quote"] == "https://huggingface.co/EleutherAI\n" + REPOSITORY and passage["url"] == "https://arxiv.org/abs/2304.01373"
    assert "section" not in passage                       # the headings of a PDF text are not found reliably, so the evidence names none
    paper = evidence["run"]["second_source"]["papers"][0]
    assert paper["status"] == "read" and paper["call"]["stored_in"] == "calls/arxiv-2304.01373" and paper["call"]["passages"] == len(vis) == 1086
    card.check(made, evidence["fields"])


def test_the_command_line_writes_the_second_set(build, model_says, tmp_path, monkeypatch, capsys):
    build(PYTHIA, NOTHING)
    asked = model_says()                                                      # the reading model finds nothing in the paper
    monkeypatch.setattr(sys, "argv", ["modelcards", "papers", "--cards", str(tmp_path), "--out", str(tmp_path / "second")])
    command.main()
    assert "1 cards written" in capsys.readouterr().out and len(asked) == 1 and asked[0]["user"].startswith("PAPER\n")
    assert os.path.exists(tmp_path / "second" / "differences.md") and os.path.exists(tmp_path / "second" / "EleutherAI__pythia-6.9b" / "card.json")
