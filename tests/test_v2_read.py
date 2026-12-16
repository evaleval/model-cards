"""The reading of a README: the table of instruction texts and its page, the value checks, the pointer check,
the reply as a whole, and stored replies of the reading model. No test calls the reading model (conftest)."""
import json
import os
import re
import sys

import pytest

from conftest import GRANITE, OLD_CARDS, SAMPLE, SAMPLE_IDS, STORED, readme_of, stored_file
from earlier_check import locate as old_locate
from modelcards import __main__ as command
from modelcards import card, llm, read
from modelcards.read import CODE, CUTOFF, LANGS, RISKS, SIZE, STEPS
from modelcards.segment import segment, visible
from test_v2_schema import EXAMPLE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPLIES = os.path.join(STORED, "replies")
DOC = """---
language: en
---
# Tiny-7B-Chat

Tiny-7B-Chat is a chat model. It was tuned on 2.5 million conversations and supports English and German.
<!-- A note for the authors: the data ends in May 2020 -->

- **Knowledge cutoff**: April 2024.
- **Code**: [tiny](https://github.com/example-lab/tiny)
- **Paper**: [report](https://github.com/example-lab/tiny/blob/main/paper.pdf)

## Limitations

The model may state wrong facts. Do not use it for medical advice.

| Model | Parameters | Training tokens |
|---|---|---|
| Tiny-7B | 7B | 15T |

| Property | Tiny-7B | Tiny-70B |
|---|---|---|
| Training tokens | 15T | 20T |
| Knowledge cutoff | April 2024 | June 2024 |
"""


def item_for(readme, field, value, starts="", about="model", upto=None, **change):
    """An answer as the reading model gives it, about the passage whose shown text begins with `starts`."""
    vis = read.passages(readme)
    n = next(k for k, s in vis.items() if s.shown.startswith(starts))
    m = next(k for k, s in vis.items() if s.shown.startswith(upto)) if upto else n
    return dict({"field": field, "from": n, "to": m, "starts": " ".join(vis[n].shown.split()[:5]), "about": about, "value": value}, **change)


def ask(readme, field, value, starts="", **more):
    """What the checks make of one answer: (value, passage, what was left out), or the reason it is refused."""
    try:
        answer, left_out = read.check(item_for(readme, field, value, starts, **more), read.passages(readme), readme)
    except read.Refused as e:
        return str(e)
    return answer["value"], answer["passages"][0], left_out


def reply(*items, request="abc", done=True):
    return "\n".join([json.dumps({"request": request})] + [x if isinstance(x, str) else json.dumps(x) for x in items] + (['{"done": true}'] if done else []))


def parsed(readme, *items, **how):
    return read.parse(reply(*items, **how), "abc", read.passages(readme), readme)


# ------------------------------------------------------------------ the table and its page

def test_the_table_has_one_row_for_each_read_field_and_the_lists_of_the_schema():
    properties = lambda section: card.SCHEMA["properties"][section]["properties"]
    assert read.READ == (LANGS, SIZE, CUTOFF, STEPS, CODE, RISKS) == card.READ and set(read.READ) < set(card.FIELDS_WITH_RISKS)
    assert set(read.READ[:5]) < set(card.FIELDS) and RISKS not in card.FIELDS              # the schema file has no section risks
    assert set(read.CHECKS) == set(read.READ) and [row["part"] for row in read.FIELDS] == list(read.READ)
    assert list(read.STEP_LIST) == properties("training_context")["adaptations"]["items"]["enum"]
    assert list(read.CATEGORIES) == card.RISKS_BLOCK["properties"]["documented_qualifications"]["items"]["properties"]["category"]["enum"]
    assert set(read.UNIT_WORD) == set(properties("training_context")["training_data_size"]["properties"]["unit"]["enum"])
    for row in read.FIELDS:                               # the instruction names every value that code accepts
        for word in {STEPS: read.STEP_LIST, RISKS: read.CATEGORIES, SIZE: tuple(read.UNIT_WORD)}.get(row["part"], ()):
            assert word in row["told"], word


def test_the_language_names_are_those_of_hugging_face():
    tags = json.load(open(os.path.join(SAMPLE, "data", "hf-tags", "models-tags-by-type.json")))
    assert read.LANGUAGE_NAMES == {x["id"]: x["label"] for x in tags["language"] if len(x["id"]) == 2 and x["label"] != x["id"]}
    assert len(read.LANGUAGE_NAMES) == 184 and set(read.LANGUAGE_NAMES) <= card.LANGUAGES


def test_every_instruction_text_reaches_the_reading_model():
    lineage = [{"id": "example/Tiny-7B", "relationship": "finetune"}, {"id": "example/Other", "relationship": "merge"}]
    sent = read.system_text() + "\n" + read.task_text("example/Tiny-7B-Chat", lineage, "abcd1234") + "\n" + read.task_text("example/Tiny-7B", [], "x")
    for row in [row for row in read.TABLE if row["part"] != "paper"]:        # the paragraph on papers goes with a paper (second.py)
        for line in row["told"].split("\n"):
            fixed = [part for part in line.replace("{request_id}", "\0").replace("{repo_id}", "\0").replace("{lineage}", "\0").replace("{bases}", "\0").split("\0")]
            assert all(part in sent for part in fixed), row["part"]
    task = read.task_text("example/Tiny-7B-Chat", lineage, "abcd1234")
    assert "Request id: abcd1234\n" in task and "repository example/Tiny-7B-Chat." in task
    assert "Hugging Face lists it as built from: example/Tiny-7B (finetune), example/Other (merge)." in task
    assert "Hugging Face lists no base model for it." in read.task_text("example/Tiny-7B", [], "x")
    assert [line.split(":")[0] for line in task.split("Fields:\n")[1].split("\n")] == ["- " + path for path in read.READ]


@pytest.mark.five_fields
def test_the_page_that_is_kept_is_the_one_of_a_run_without_quotations(monkeypatch, capsys):
    page = open(os.path.join(ROOT, "schema", "reading-instructions-v2.md")).read()
    monkeypatch.setattr(sys, "argv", ["modelcards", "instructions"])
    command.main()
    assert capsys.readouterr().out == page == read.instruction_page() + "\n"
    assert page.split("\n")[2].startswith("Five fields of a card are read from the README")
    assert "Documented qualifications" not in page and "risks." not in page and "quotation on the card" not in page
    assert page.count("**Told.** ") == page.count("**Checked.** ") == 7 and page.count("\n## ") == 9 and len(page.split()) < 1800
    assert "## For a paper, in the second set of cards" in page and "The README leads" in page
    for path in read.READ[:5]:
        assert "(`%s`)" % path in page
    assert [row["part"] for row in read.asked()] == list(read.READ[:5]) and read.READ[5] == RISKS


def test_the_instruction_page_is_in_step_with_the_table(monkeypatch, capsys):
    page = read.instruction_page() + "\n"                 # with the quotations, which is the optional addition
    assert page.split("\n")[2].startswith("Six fields of a card are read from the README")
    named = [row for row in read.TABLE if row.get("name")]
    assert list(dict.fromkeys(row["name"] for row in named)) == ["For all fields", "Languages", "Training data size", "Data cutoff",
                                                                 "Adaptations", "Code repository", "Documented qualifications",
                                                                 "For a paper, in the second set of cards"]
    for row in named:                                     # every text of the table stands on the page, word for word
        assert row["told"] + "\n" in page and row.get("checked", "") + "\n" in page, row["name"]
        for text, added in row.get("settings", []):
            assert text + ("*" if added else "") in page.split("## Settings of the checks")[1], text
    for path in read.READ:
        assert "(`%s`)" % path in page
    assert page.count("**Told.** ") == page.count("**Checked.** ") == 8 and page.count("\n## ") == 10 and len(page.split()) < 2000          # 1950 until the words of the steps came onto the page (16 December)
    # left out are the form of a reply and the frame of the task, and nothing else
    assert [row["part"] for row in read.TABLE if not row.get("name")] == ["system", "task", "lineage", "no lineage"]
    assert [row["told"].startswith("Answer with one line of JSON") for row in read.TABLE if not row.get("name")][0]


def test_the_page_opens_with_the_words_it_uses():
    page = read.instruction_page()
    assert page.index("\n## Words used on this page\n") < page.index("\n## For all fields\n")
    words = page.split("\n## Words used on this page\n")[1].split("\n## ")[0].strip().split("\n")
    assert [line.split("**")[1] for line in words] == ["README", "Metadata", "Chat template", "Base model", "Reading model", "Passage",
                                                        "Series", "Bound"]
    for line in words:                                    # one sentence each
        assert line.startswith("- **") and line.endswith(".") and not re.search(r"[.!?] ", line), line


def test_the_settings_carry_the_mark():
    listed = read.instruction_page().split("\n## Settings of the checks\n")[1]
    assert listed.strip().startswith("The settings the checks run with. A star marks a setting that the first plan of the reading did not name.")
    for setting in ("a statement about the model's own series counts like one about the model", 'a bound such as "more than" counts as the number',
                    "each quotation carries the heading it stands under", "the quotation is shown without Markdown marks"):
        assert setting + "*" in listed, setting
    settings = [added for row in read.TABLE for _, added in row.get("settings", [])]
    assert len(re.findall(r"\*(?=[;.])", listed)) == sum(settings) == 15 and len(settings) == 20     # five are of the first plan
    assert "10 quotations" not in read.instruction_page() and "At most" not in read.task_text("a/b", [], "x")       # no limit (30 November)


def test_the_page_names_every_condition_for_the_cutoff_of_the_chat_template():
    """What the page says of the chat template. That code applies each condition is tested in test_v2_card.py
    (the cutoff of the chat template, the README states the cutoff, a README that was not read in full) and in
    test_v2_facts.py (the cutoff of a chat template counts only as the model's own line)."""
    checked = next(row["checked"] for row in read.FIELDS if row["part"] == CUTOFF)
    assert "Code takes the cutoff line of the chat template only if all of this holds." in checked
    for condition in ("The README was read in full, or the repository has none.",
                      "No answer of the reading speaks of a cutoff at all, also not one about a base model and not one that failed a check.",
                      "The chat template names one cutoff date.",
                      "Every base model that is declared could be compared, which needs Hugging Face to list it and to give its record.",
                      "No base model's chat template has the same line."):
        assert condition in checked and condition in read.instruction_page(), condition


def test_no_instruction_text_breaks_the_rules_of_style():
    texts = read.instruction_page() + read.system_text() + read.task_text("a/b", [], "x")
    assert "\u2014" not in texts and "\u2013" not in texts and "ra" "ther" not in texts.lower()


# ------------------------------------------------------------------ the pointer check

def test_the_quotation_is_cut_from_the_stored_readme():
    value, passage, left_out = ask(DOC, RISKS, "limitation", "The model may state")
    assert (value, left_out) == ("limitation", None) and passage["quote"] == "The model may state wrong facts."
    assert DOC.split("\n")[passage["line_from"] - 1] == "The model may state wrong facts. Do not use it for medical advice."
    assert passage["line_from"] == passage["line_to"] == 15 and passage["section"] == ["Tiny-7B-Chat", "Limitations"]
    value, passage, _ = ask(DOC, STEPS, ["instruction-tuned"], "Tiny-7B-Chat is a chat", upto="It was tuned on")       # a range
    assert passage["quote"] == "Tiny-7B-Chat is a chat model. It was tuned on 2.5 million conversations and supports English and German."
    assert passage["to"] == passage["from"] + 1


def test_a_wrong_number_is_corrected_by_the_first_words_or_refused():
    right = item_for(DOC, RISKS, "limitation", "The model may state")
    off_by_one = dict(right, **{"from": right["from"] + 1, "to": right["to"] + 1})
    answers, refused, _ = parsed(DOC, off_by_one)
    assert answers[0]["passages"][0]["quote"] == "The model may state wrong facts." and not refused
    answers, refused, _ = parsed(DOC, dict(off_by_one, starts="may state wrong facts"))               # words from the middle
    assert not answers and refused[0]["reason"] == "passage number and first words do not match"
    for change, reason in (({"from": 99, "to": 99}, "passage numbers are not in the README"),
                           ({"from": "3"}, "passage numbers are not in the README"),
                           ({"from": True, "to": True}, "passage numbers are not in the README"),
                           ({"to": right["from"] - 1}, "passage numbers are not in the README"),
                           ({"from": 1, "to": 21, "starts": "# Tiny-7B-Chat"}, "range of more than 20 passages"),
                           ({"about": "sibling"}, "no valid 'about'"), ({"field": "identity.license"}, "unknown field"),
                           ({"field": ["x"]}, "unknown field")):
        long = DOC + "\n".join("\n\nSentence number %d." % k for k in range(30))
        answers, refused, _ = parsed(long, dict(right, **change))
        assert not answers and refused[0]["reason"] == reason and refused[0]["answer"] == dict(right, **change), change


# Passages as READMEs of the trial of 30 November 2026 word them. The reading model named the right number for
# each and copied the words without the label in bold or without the address of the link, and the check refused
# all of these answers.
MARKED = """# Tiny-7B

**Intended Use Cases** Tiny is intended for commercial and research use in English.

**Data Freshness** The pretraining data has a cutoff of September 2022, but some tuning data is more recent.

### Method

[ORPO tuned](https://example.org/blog/orpo.html) with 4x A100 for 2 epochs.

* [Tiny-7B-Base](https://huggingface.co/example-lab/Tiny-7B-Base) model was pre-trained for over 25T tokens of text.

All our [reference implementations][1] demos contain these safeguards by default.

See <a href="https://github.com/example-lab/tiny">the Tiny repository</a> of the lab for the code.

🏡 [Tiny Portal](https://example.org/tiny) 📰 [Tiny Blog](https://example.org/blog) 👩‍🍳 [Tiny Cookbook](https://github.com/example-lab/TinyCookBook)

+ High-Risk Scenarios: Developers should assess the suitability of the model in high-risk scenarios.

- **Out-of-scope Uses** Use in any manner that violates applicable laws is not allowed.

__Safety__ The model may produce harmful text.

**Resources**

- Learn about the latest updates of Tiny on the page of the lab.

[1]: https://github.com/example-lab/demos
"""


@pytest.mark.parametrize("field,value,begins,copied,about,expected", [
    (LANGS, ["en"], "**Intended Use Cases**", "Tiny is intended for commercial", "family", ["en"]),
    (CUTOFF, "September 2022", "**Data Freshness**", "The pretraining data has a", "family", "2022-09"),
    (STEPS, ["aligned"], "[ORPO tuned]", "ORPO tuned with 4x A100", "model", ["aligned"]),
    (SIZE, {"amount": "25T", "unit": "tokens"}, "* [Tiny-7B-Base]", "Tiny-7B-Base model was pre-trained for", "base", {"value": 25 * 10 ** 12, "unit": "tokens"}),
    (RISKS, "safeguard", "All our [reference", "All our reference implementations demos", "model", "safeguard"),
    (CODE, "https://github.com/example-lab/tiny", "See the Tiny repository <", "See the Tiny repository of", "model", "https://github.com/example-lab/tiny"),
    (CODE, "https://github.com/example-lab/TinyCookBook", "🏡 [Tiny Portal]", "🏡 Tiny Portal 📰 Tiny", "family", "https://github.com/example-lab/TinyCookBook"),
    (RISKS, "usage-condition", "- **Out-of-scope Uses**", "Use in any manner that", "model", "usage-condition"),       # a label after a list marker
    (RISKS, "limitation", "__Safety__", "The model may produce harmful", "model", "limitation"),                         # the other spelling of bold
])
def test_the_copied_words_may_lack_a_label_in_bold_and_the_address_of_a_link(field, value, begins, copied, about, expected):
    vis = read.passages(MARKED)
    n = next(k for k, s in vis.items() if s.shown.startswith(begins))
    item = {"field": field, "from": n, "to": n, "starts": copied, "about": about, "value": value}
    answer, left_out = read.check(item, vis, MARKED)
    assert (answer["value"], left_out, answer["passages"][0]["from"]) == (expected, None, n)
    assert answer["passages"][0]["quote"] == MARKED[vis[n].start:vis[n].end] and vis[n].shown.startswith(begins)
    moved, _ = read.check(dict(item, **{"from": n + 1, "to": n + 1}), vis, MARKED)          # a wrong number is still corrected by these words
    assert moved["passages"][0]["from"] == n and moved["value"] == expected
    assert old_locate(vis, n, copied) is None                                               # the check of the old pipeline refuses each of them


def test_a_pointer_that_the_old_check_resolves_is_resolved_as_before():
    """Over the stored READMEs of the sample: for every passage, its number with its own first five words, and for
    every fourth passage the number of the passage before it with those words. The new check gives what the old
    one gives wherever the old one gives a passage."""
    readmes = [i for i in SAMPLE_IDS if stored_file(i, "README.md")]
    pointers = resolved = 0
    for repo_id in readmes:
        vis = read.passages(readme_of(repo_id))
        for k, s in vis.items():
            words = " ".join(s.shown.split()[:5])
            for n in (k, k - 1) if k % 4 == 0 else (k,):
                old, new = old_locate(vis, n, words), read.locate(vis, n, words)
                pointers, resolved = pointers + 1, resolved + (old is not None)
                assert old is None or new == old, (repo_id, n, words)
    assert (len(readmes), pointers, resolved) == (143, 8069, 7890)


def test_what_the_check_of_the_first_words_still_refuses():
    vis = read.passages(MARKED)
    number = lambda begins: next(k for k, s in vis.items() if s.shown.startswith(begins))
    risk, label = number("+ High-Risk Scenarios"), number("**Resources**")
    assert read.locate(vis, risk, "+ High-Risk Scenarios: Developers should") == risk
    assert read.locate(vis, risk, "+ High-Risk Scenarios: Developes should") is None                  # a word that the passage does not hold
    assert read.locate(vis, risk, "should assess the suitability of") is None                         # words from the middle
    assert read.locate(vis, number("**Intended Use Cases**"), "is intended for commercial and") is None
    assert read.locate(vis, number("[ORPO tuned]"), "tuned with 4x A100 for") is None                 # the text of the link is not left out
    assert read.locate(vis, label, "Resources") == label                                              # the label itself is still the passage
    assert read.locate(vis, label, "Learn about the latest updates") == label + 1                     # a label alone does not begin with the next passage
    assert read.locate(vis, number("**Intended Use Cases**"), "The pretraining data has a") == number("**Data Freshness**")
    twice = MARKED + "\n**Note** Tiny is intended for commercial use only.\n"
    vis = read.passages(twice)
    first = next(k for k, s in vis.items() if s.shown.startswith("**Intended Use Cases**"))
    assert read.locate(vis, first, "Tiny is intended for commercial") == first                        # the number decides between two passages
    assert read.locate(vis, 1, "Tiny is intended for commercial") is None                             # and without it the words do not
    sentences = ("# M\n\n**Do not** use the model for medical advice.\n\nUse the model for research and teaching.\n\n"
                 "**Never** deploy this model without a person in the loop.\n\n## Other\n\nLlama is intended for research use.\n\n"
                 "**Note** Llama is intended for commercial use too.\n\nOther passage here.\n")
    vis = read.passages(sentences)
    at = lambda begins: next(k for k, s in vis.items() if s.shown.startswith(begins))
    assert read.locate(vis, at("**Do not**"), "Use the model for") == at("Use the model for")         # words in bold that the sentence goes on from
    assert read.locate(vis, at("**Never**"), "deploy this model without") is None                     # are no label
    assert read.locate(vis, at("Other passage"), "Llama is intended for") == at("Llama is intended for")       # the passage that begins with the
    assert read.locate(vis, at("**Note**"), "Llama is intended for") == at("Llama is intended for")            # words as shown comes first
    assert read.locate(vis, at("**Note**"), "Llama is intended for commercial") == at("**Note**")
    for n, words in ((at("**Do not**"), "Use the model for"), (at("Other passage"), "Llama is intended for"), (at("**Note**"), "Llama is intended for")):
        assert read.locate(vis, n, words) == old_locate(vis, n, words)


FENCES = """# Tiny-7B

```python
print("one")

```python
# infer
print("two")
```

## Limitations

The model may state wrong facts.

````
print("three")
```
````

~~~
print("four")
```
~~~
Do not use it for medical advice.

<!-- ```python
hidden -->

```
left open
"""


def test_a_code_block_ends_where_markdown_ends_it():
    """A closing fence holds nothing but its marks, of the kind and at least the number of the opening ones. A line
    such as ```python inside a block is a line of the code. The splitter of the old pipeline closes the block
    there, which turns the rest of such a README inside out: code is shown as sentences and sentences as code."""
    line = lambda offset: FENCES.count("\n", 0, offset) + 1
    seen = [(s.kind, line(s.start), line(s.end - 1)) for s in read.split(FENCES) if s.n]
    assert seen == [("heading", 1, 1), ("code", 3, 9), ("heading", 11, 11), ("text", 13, 13), ("code", 15, 18), ("code", 20, 23),
                    ("text", 24, 24), ("code", 29, 30)]
    old = [(s.kind, line(s.start), line(s.end - 1)) for s in segment(FENCES, "markdown") if s.n]
    assert ("heading", 7, 7) in old and ("code", 3, 6) in old                           # what the old splitter makes of it
    for s in read.split(FENCES):
        if s.kind == "code":
            assert s.shown == FENCES[s.start:s.end]                                     # shown as it stands in the README
    block = next(s for s in read.split(FENCES) if s.kind == "code")
    assert block.shown.count("```python") == 2 and block.shown.endswith('print("two")\n```')
    assert [s.shown for s in read.passages(FENCES).values() if s.kind == "text"] == ["The model may state wrong facts.", "Do not use it for medical advice."]
    assert [(s.start, s.end, s.kind, s.n, s.shown) for s in read.split(DOC)] == [(s.start, s.end, s.kind, s.n, s.shown) for s in segment(DOC, "markdown")]


def test_a_line_with_more_after_the_marks_closes_no_block():
    text = "```\nx\n``` ```\ny\n```\nText after.\n"
    assert [(s.kind, s.shown) for s in read.split(text) if s.n] == [("code", "```\nx\n``` ```\ny\n```"), ("text", "Text after.")]
    assert [(s.kind, s.shown) for s in segment(text, "markdown") if s.n][0] == ("code", "```\nx\n``` ```")                # the old splitter
    crlf = "```python\r\nx = 1\r\n```python\r\ny = 2\r\n```\r\nText after.\r\n"
    assert [(s.kind, s.shown) for s in read.split(crlf) if s.n] == [("code", crlf[:crlf.index("Text") - 2]), ("text", "Text after.")]


def test_the_code_blocks_of_the_stored_readmes():
    """Of the stored READMEs two change: one of the registry sample, and one of the trial (below). In both an opening
    fence follows a block that was never closed, and the old splitter showed the text after it as code."""
    readmes = [i for i in SAMPLE_IDS if stored_file(i, "README.md")]
    readmes += [name.replace("__", "/", 1) for name in sorted(os.listdir(OLD_CARDS)) if "__" in name and name.replace("__", "/", 1) not in readmes]
    same = lambda text: [(s.start, s.end, s.kind, s.n, s.shown) for s in read.split(text)] == [(s.start, s.end, s.kind, s.n, s.shown) for s in segment(text, "markdown")]
    assert [repo_id for repo_id in readmes if not same(readme_of(repo_id))] == ["HuggingFaceTB/SmolLM-360M"]
    text = readme_of("HuggingFaceTB/SmolLM-360M")
    line = lambda offset: text.count("\n", 0, offset) + 1
    assert [(line(s.start), line(s.end - 1)) for s in read.split(text) if s.kind == "code"] == [(32, 34), (38, 62), (63, 66), (71, 82), (83, 90), (121, 127)]
    assert [(line(s.start), line(s.end - 1)) for s in segment(text, "markdown") if s.kind == "code"][1:3] == [(38, 51), (62, 63)]


def test_the_readme_of_the_trial_whose_limitations_were_shown_as_code():
    """togethercomputer/RedPajama-INCITE-7B-Base as fetched on 30 November 2026. The old splitter showed everything
    below line 132 as one code block, so the card got no quotation and no amount of training data."""
    text = open(os.path.join(STORED, "fences", "RedPajama-INCITE-7B-Base", "README.md"), "rb").read().decode("utf-8", "replace")
    line = lambda offset: text.count("\n", 0, offset) + 1
    assert [(line(s.start), line(s.end - 1)) for s in segment(text, "markdown") if s.kind == "code"] == [(34, 61), (69, 72), (76, 106), (132, 213)]
    assert [(line(s.start), line(s.end - 1)) for s in read.split(text) if s.kind == "code"] == [(34, 61), (69, 72), (76, 132)]
    vis = read.passages(text)
    assert len(vis) == 80 and len(visible(segment(text, "markdown"))) == 35
    limit = next(k for k, s in vis.items() if s.shown.startswith("It is the responsibility of the end user"))
    answer, _ = read.check({"field": RISKS, "from": limit, "to": limit, "starts": "It is the responsibility of", "about": "model", "value": "usage-condition"}, vis, text)
    assert answer["passages"][0]["heading"] == "Misuse, Malicious Use, and Out-of-Scope Use" and answer["passages"][0]["line_from"] == 144
    tokens = next(k for k, s in vis.items() if "1.001T" in s.shown)
    answer, _ = read.check({"field": SIZE, "from": tokens, "to": tokens, "starts": "- **Num of Tokens:** 1.001T", "about": "model",
                            "value": {"amount": "1.001T", "unit": "tokens"}}, vis, text)
    assert answer["value"] == {"value": 1001 * 10 ** 9, "unit": "tokens"}


# ------------------------------------------------------------------ languages

def test_a_language_is_kept_only_if_the_passage_names_it():
    said = "Supported languages: English, German, Spanish and Norwegian Bokmål (nb)."
    assert ask(said, LANGS, ["nb", "es", "en", "de"])[0] == ["en", "de", "es", "nb"]             # in the order of the passage
    value, _, left_out = ask(said, LANGS, ["en", "fr", "it", "ja"])
    assert value == ["en"] and left_out == "left out, because neither the English name of the language nor the code stands in the passage: fr, it, ja"
    value, _, left_out = ask(said, LANGS, ["EN", "fil", "multilingual"])
    assert value == ["en"] and left_out == "left out, because it is no ISO 639-1 code: fil, multilingual"
    assert ask(said, LANGS, ["no"]).startswith("left out, because neither")                        # Norwegian inside Norwegian Bokmål
    assert ask("It speaks Norwegian Bokmål and Norwegian.", LANGS, ["nb", "no"])[0] == ["nb", "no"]
    assert ask("Languages: Maori, Guarani and malayalam.", LANGS, ["mi", "gn", "ml", "ms"])[0] == ["mi", "gn", "ml"]    # accents, case, Malay
    for value in ("en", [], ["en", 3], None, {"en": 1}):
        assert ask(said, LANGS, value) == "the value is not a list of language codes"


def test_a_language_code_counts_only_between_punctuation():
    assert ask("- **Languages**: en, de, fr", LANGS, ["en", "de", "fr"])[0] == ["en", "de", "fr"]
    assert ask("Full support: Bokmål (nb) and Nynorsk (nn).", LANGS, ["nb", "nn"])[0] == ["nb", "nn"]
    assert ask("| Language | en |\n|---|---|\n| Tokens | 5 |", LANGS, ["en"], "(table header)")[0] == ["en"]
    # a word of the sentence is no code: it (Italian), is (Icelandic), no (Norwegian), en and de in running text
    said = "The model supports over 1000 languages and long context, it uses only open data and no private data, and it is fast en route to de facto use."
    assert ask(said, LANGS, ["it", "is", "no", "en", "de"]).startswith("left out, because neither the English name")
    assert ask("Sectors: IT, finance and law (NO, SE).", LANGS, ["it", "no", "se"]).startswith("left out")    # a code is in lower case
    # the marks of an HTML table and the end of a web address are no codes: tr (Turkish), th (Thai), br (Breton), co (Corsican)
    html = "<table><tr><th>Language</th><th>Score</th></tr>\n<tr><td>English<br>(en)</td><td>See https://huggingface.co/x</td></tr></table>"
    value, _, left_out = ask(html, LANGS, ["en", "tr", "th", "br", "co"], "Language: English")
    assert value == ["en"] and left_out.endswith("stands in the passage: tr, th, br, co")


# ------------------------------------------------------------------ training data size

@pytest.mark.parametrize("words,unit,number,bound", [
    ("15T", "tokens", 15 * 10 ** 12, None), ("12 trillion", "tokens", 12 * 10 ** 12, None), ("2.5 million", "examples", 2500000, None),
    ("1,000B tokens", "tokens", 10 ** 12, None), ("500k", "examples", 500000, None), ("12.875 trillion", "tokens", 12875 * 10 ** 9, None),
    ("299,892,736,000", "tokens", 299892736000, None), ("39'486'703 samples", "examples", 39486703, None), ("0.315T", "tokens", 315 * 10 ** 9, None),
    ("185,193 samples", "examples", 185193, None), ("3 Billion Tokens", "tokens", 3 * 10 ** 9, None), ("7 thousand rows", "examples", 7000, None),
    ("over 3B tokens", "tokens", 3 * 10 ** 9, "over"), ("More than 10 Trillion", "tokens", 10 ** 13, "more than"), ("~250M", "tokens", 250 * 10 ** 6, "~"),
    (">6B", "tokens", 6 * 10 ** 9, ">"), ("up to 9 trillion", "tokens", 9 * 10 ** 12, "up to"), ("10M+", "examples", 10 ** 7, "+"),
    ("approximately 4 trillion tokens", "tokens", 4 * 10 ** 12, "approximately"),
    ("27.7 TB", "bytes", 277 * 10 ** 11, None), ("426 MB", "bytes", 426 * 10 ** 6, None), ("800GB", "bytes", 8 * 10 ** 11, None), ("512 bytes", "bytes", 512, None),
])
def test_an_amount_in_words_becomes_a_number(words, unit, number, bound):
    assert read.amount_of(words, unit) == (number, bound)


@pytest.mark.parametrize("words,unit", [
    ("twenty trillion", "tokens"), ("a lot", "tokens"), ("", "tokens"), ("T", "tokens"),
    ("100.000", "examples"), ("1.5", "tokens"),                   # a decimal point without a multiplier
    ("0.0001k", "tokens"), ("0", "tokens"),                         # no whole number of at least one
    ("12T words", "tokens"), ("27.7 TB", "tokens"), ("40 hours", "examples"), ("5 GB", "examples"), ("3 gazillion", "tokens"),
    ("3M diverse samples", "examples"), ("12T and 10T", "tokens"), ("4,9 trillion", "tokens"), ("100 000", "examples"),
])
def test_words_that_are_no_amount_are_refused(words, unit):
    with pytest.raises(read.Refused):
        read.amount_of(words, unit)


def test_an_amount_has_to_stand_in_the_passage_with_its_unit():
    said = "It was pretrained on more than 35 trillion tokens and tuned on **3M** diverse samples."
    value, passage, _ = ask(said, SIZE, {"amount": "35 trillion", "unit": "tokens"})
    assert value == {"value": 35 * 10 ** 12, "unit": "tokens"} and passage["words"] == "35 trillion" and passage["bound"] == "more than"
    value, passage, _ = ask(said, SIZE, {"amount": "3M", "unit": "examples"})
    assert value == {"value": 3000000, "unit": "examples"} and passage["words"] == "3M" and "bound" not in passage
    assert ask(said, SIZE, {"amount": "more than 35 Trillion tokens", "unit": "tokens"})[1]["bound"] == "more than"
    assert ask(said, SIZE, {"amount": "30 trillion", "unit": "tokens"}) == "the words of the amount do not stand in the passage"
    assert ask(said, SIZE, {"amount": "5 trillion", "unit": "tokens"}) == "the words of the amount do not stand in the passage"       # inside 35
    assert ask("It saw 0.315T tokens.", SIZE, {"amount": "315T", "unit": "tokens"}) == "the words of the amount do not stand in the passage"
    assert ask("It saw 12.875 trillion tokens.", SIZE, {"amount": "12", "unit": "tokens"}) == "the words of the amount do not stand in the passage"
    assert ask("Trained on 40T words of text.", SIZE, {"amount": "40T", "unit": "tokens"}) == "no word for the unit tokens stands in the passage"
    assert ask("Trained on 500 hours of speech.", SIZE, {"amount": "500", "unit": "examples"}) == "no word for the unit examples stands in the passage"
    assert ask("The corpus has 27.7 TB.", SIZE, {"amount": "27.7 TB", "unit": "bytes"})[0] == {"value": 277 * 10 ** 11, "unit": "bytes"}
    for value in ("35 trillion tokens", {"amount": 35, "unit": "tokens"}, {"amount": "35 trillion", "unit": "words"}, {"amount": "35 trillion"}, None):
        assert ask(said, SIZE, value) == "the value is not an amount in words with a unit of tokens, examples or bytes"


def test_a_table_row_with_different_amounts_is_refused():
    refused = "the table row holds different amounts, and code cannot tell which one is this model's"
    assert ask(DOC, SIZE, {"amount": "15T", "unit": "tokens"}, "Property: Training tokens") == refused
    assert ask(DOC, SIZE, {"amount": "20T", "unit": "tokens"}, "Property: Training tokens") == refused
    # the same cell said of a base model is kept, because it fills no field
    assert ask(DOC, SIZE, {"amount": "15T", "unit": "tokens"}, "Property: Training tokens", about="base")[0] == {"value": 15 * 10 ** 12, "unit": "tokens"}
    # one amount of that unit in the row: the parameter count in the next cell is no amount of tokens
    assert ask(DOC, SIZE, {"amount": "15T", "unit": "tokens"}, "Model: Tiny-7B | Parameters")[0] == {"value": 15 * 10 ** 12, "unit": "tokens"}
    same = "| Model | Small | Large |\n|---|---|---|\n| Training tokens | 12T | 12T |"
    assert ask(same, SIZE, {"amount": "12T", "unit": "tokens"}, "Model: Training tokens")[0] == {"value": 12 * 10 ** 12, "unit": "tokens"}


# ------------------------------------------------------------------ data cutoff

@pytest.mark.parametrize("words,date", [
    ("April 2024", "2024-04"), ("Apr 2024", "2024-04"), ("Sept. 2024", "2024-09"), ("December of 2023", "2023-12"), ("March, 2023", "2023-03"),
    ("May 1, 2025", "2025-05"), ("1 May 2025", "2025-05"), ("May 1st, 2025", "2025-05"), ("1st of May 2025", "2025-05"),      # no day
    ("2023-12", "2023-12"), ("2023-12-31", "2023-12"), ("04/2024", "2024-04"), ("2024", "2024"), ("June 2024.", "2024-06"),
    ("mid 2024", None), ("early 2024", None), ("Q4 2023", None), ("08/18/2025", None), ("13/2024", None), ("Smarch 2024", None),
    ("2024-13", None), ("20245", None), ("1824", None), ("soon", None), ("", None), ("April", None), ("April 32, 2024", None),
])
def test_a_date_in_words_becomes_a_date_of_the_card(words, date):
    assert read.date_of(words) == date
    if date:
        assert card.SCHEMA["properties"]["training_context"]["properties"]["data_cutoff"]["pattern"] and \
            __import__("re").fullmatch(card.SCHEMA["properties"]["training_context"]["properties"]["data_cutoff"]["pattern"], date)


def test_a_cutoff_has_to_stand_in_the_passage():
    value, passage, _ = ask(DOC, CUTOFF, "April 2024", "- **Knowledge cutoff**")
    assert value == "2024-04" and passage["words"] == "April 2024" and passage["quote"] == "- **Knowledge cutoff**: April 2024."
    assert ask(DOC, CUTOFF, "2024", "- **Knowledge cutoff**")[0] == "2024"                                # the year alone
    assert ask(DOC, CUTOFF, "May 2024", "- **Knowledge cutoff**") == "the words of the date do not stand in the passage"
    assert ask(DOC, CUTOFF, "April", "- **Knowledge cutoff**") == "the words are no date that code can read"
    assert ask(DOC, CUTOFF, ["April 2024"], "- **Knowledge cutoff**") == "the value is not a date in words"
    assert ask("The data ends in 2023-04-15.", CUTOFF, "2023-04")[0] == "2023-04"
    assert ask("The data ends in 12023-04.", CUTOFF, "2023-04") == "the words of the date do not stand in the passage"


def test_what_an_html_comment_holds_is_not_in_the_passage():
    said = "The data is public <!-- and ends in May 2020, with 9 trillion tokens --> web text in English."
    assert ask(said, CUTOFF, "May 2020") == "the words of the date do not stand in the passage"
    assert ask(said, SIZE, {"amount": "9 trillion", "unit": "tokens"}) == "the words of the amount do not stand in the passage"
    assert ask(said, LANGS, ["en"])[0] == ["en"]
    vis = read.passages(DOC)                                                # a comment of its own is no passage at all
    assert not [s for s in vis.values() if "May 2020" in s.shown] and "language: en" not in read.render(vis.values())


def test_a_table_row_with_different_cutoff_dates_is_refused():
    assert ask(DOC, CUTOFF, "April 2024", "Property: Knowledge cutoff") == (
        "the table row holds different cutoff dates, and code cannot tell which one is this model's")
    assert ask(DOC, CUTOFF, "April 2024", "Property: Knowledge cutoff", about="base")[0] == "2024-04"
    one = "| Model | Released | Knowledge cutoff |\n|---|---|---|\n| Tiny-7B | June 2024 | April 2024 |"
    assert ask(one, CUTOFF, "April 2024", "Model: Tiny-7B")[0] == "2024-04"                 # the release date is in another column


# ------------------------------------------------------------------ adaptations, code repository, qualifications

def test_a_step_has_to_be_one_of_the_four():
    tuned = DOC.replace("is a chat model.", "is a chat model that was aligned with DPO.")
    assert ask(tuned, STEPS, ["aligned", "instruction-tuned"], "Tiny-7B-Chat is")[0] == ["instruction-tuned", "aligned"]    # in the order of the list
    value, _, left_out = ask(tuned, STEPS, ["aligned", "merged", "instruction_tuned"], "Tiny-7B-Chat is")
    assert value == ["aligned"] and left_out == 'left out, because it is none of the four steps: "merged", "instruction_tuned"'
    assert ask(DOC, STEPS, ["quantized"], "Tiny-7B-Chat is") == 'left out, because it is none of the four steps: "quantized"'
    for value in ("instruction-tuned", [], None, {"aligned": True}):
        assert ask(DOC, STEPS, value, "Tiny-7B-Chat is") == "the value is not a list of steps"


def test_a_code_repository_is_a_link_of_the_passage_to_a_repository():
    assert ask(DOC, CODE, "https://github.com/example-lab/tiny", "- **Code**")[0] == "https://github.com/example-lab/tiny"
    for same in ("http://github.com/Example-Lab/Tiny/", "https://github.com/example-lab/tiny.git", "github.com/example-lab/tiny",
                 "[tiny](https://github.com/example-lab/tiny)"):
        assert ask(DOC, CODE, same, "- **Code**")[0] == "https://github.com/example-lab/tiny"       # written as the README writes it
    assert ask(DOC, CODE, "https://github.com/example-lab/other", "- **Code**") == "the link does not stand in the passage"
    assert ask(DOC, CODE, "https://github.com/example-lab/tiny", "- **Paper**") == "the link leads to a file or a page inside a repository, not to the repository"
    for value in ("example-lab/tiny", "https://gitlab.com/example-lab/tiny", "https://github.com/example-lab", None, ["https://github.com/example-lab/tiny"]):
        assert ask(DOC, CODE, value, "- **Code**") == "the value is no link to a GitHub repository"
    folder = "The code is in https://github.com/Example-Lab/models/tree/main/tiny. Issues go to https://github.com/Example-Lab/models/issues."
    assert ask(folder, CODE, "https://github.com/example-lab/models/tree/main/tiny", "The code is in")[0] == "https://github.com/Example-Lab/models"
    assert ask(folder, CODE, "https://github.com/example-lab/models", "Issues go to").startswith("the link leads to a file or a page")
    two = "Built with [a tool](https://github.com/tool-maker/tool) and released at https://github.com/example-lab/tiny."
    assert ask(two, CODE, "https://github.com/example-lab/tiny")[0] == "https://github.com/example-lab/tiny"
    assert ask(two, CODE, "https://github.com/tool-maker/tool")[0] == "https://github.com/tool-maker/tool"      # the account is checked in card.py


def test_a_qualification_is_one_sentence_with_one_category():
    assert ask(DOC, RISKS, "usage-condition", "Do not use it")[1]["quote"] == "Do not use it for medical advice."
    for value in ("risk", "limitations", ["limitation"], None):
        assert ask(DOC, RISKS, value, "Do not use it") == "the value is none of the three categories"
    not_a_sentence = "a quotation is one sentence or list item, not a range, a heading, a code block or a table row"
    assert ask(DOC, RISKS, "limitation", "## Limitations") == not_a_sentence
    assert ask(DOC, RISKS, "limitation", "Model: Tiny-7B | Parameters") == not_a_sentence
    assert ask(DOC, RISKS, "limitation", "The model may state", upto="Do not use it") == not_a_sentence
    assert ask("```\nwarning: slow\n```", RISKS, "limitation") == not_a_sentence
    item = ask(DOC, RISKS, "limitation", "- **Knowledge cutoff**")[1]                  # a list item
    assert item["quote"] == "- **Knowledge cutoff**: April 2024." and item["quotation"] == "Knowledge cutoff: April 2024."
    other = ask(DOC, CUTOFF, "April 2024", "- **Knowledge cutoff**")[1]                # only a qualification has a quotation and a heading
    assert "quotation" not in other and "heading" not in other


def test_a_quotation_carries_the_nearest_heading_above_it():
    readme = ("It is small.\n\n# Tiny\n\nIt may be wrong.\n\n## Use\n\n### Out of **scope**\n\n- Medical advice.\n\n"
              "## <img src='x.png'>\n\nIt is slow.\n\n# Other\n\nIt forgets.\n")
    under = lambda words: ask(readme, RISKS, "limitation", words)[1]
    assert under("It is small")["heading"] is None and under("It is small")["section"] == []          # above the first heading
    assert under("It may be wrong")["heading"] == "Tiny"
    assert under("- Medical advice")["heading"] == "Out of **scope" and under("- Medical advice")["section"] == ["Tiny", "Use", "Out of **scope"]
    assert under("It is slow")["heading"] == "Tiny" and under("It is slow")["section"] == ["Tiny", ""]      # a heading without words is passed over
    assert under("It forgets")["heading"] == "Other"


# ------------------------------------------------------------------ the quotation without Markdown marks

def quotation(readme, words=""):
    """What the card shows for the first passage that holds `words`, and the text as cut from the README."""
    vis = read.passages(readme)
    n = next(k for k, s in vis.items() if words in s.shown)
    item = {"field": RISKS, "from": n, "to": n, "starts": " ".join(vis[n].shown.split()[:5]), "about": "model", "value": "limitation"}
    passage = read.check(item, vis, readme)[0]["passages"][0]
    return passage["quotation"], passage["quote"]


def letters(text):
    return re.sub(r"[\W_]", "", text)


# the text of a README, words of the passage that is quoted, its quotation, and what was taken out that holds a letter or a digit
CLEANED = [
    ("- Use in violation of applicable laws or regulations.", "Use in",
     "Use in violation of applicable laws or regulations.", []),
    ("*   The scope of the training dataset determines the subject areas the model\n        can handle effectively.", "The scope",
     "The scope of the training dataset determines the subject areas the model can handle effectively.", []),
    ("*   **Perpetuation of biases:** It's encouraged to perform continuous monitoring\n    (using evaluation metrics, human review) and the exploration.", "Perpetuation",
     "Perpetuation of biases: It's encouraged to perform continuous monitoring (using evaluation metrics, human review) and the exploration.", []),
    ("*   Guidelines are provided, see the\n        [Responsible Generative AI\n        Toolkit](https://ai.google.dev/gemma/responsible).", "Guidelines",
     "Guidelines are provided, see the Responsible Generative AI Toolkit.", ["(https://ai.google.dev/gemma/responsible)"]),
    ("+ ***Never*** rely on it alone, and do __not__ use it for _medical_ or *legal* advice.", "Never",
     "Never rely on it alone, and do not use it for medical or legal advice.", []),
    ("  - **_Do not_** deploy it without *a **human** check*.", "Do not",
     "Do not deploy it without a human check.", []),
    ("1) the model is slow on 3 of 4 tasks", "1) the model", "the model is slow on 3 of 4 tasks", ["1"]),          # the number of a list marker
    ("10. it fails above 4,096 tokens", "10. it fails", "it fails above 4,096 tokens", ["10"]),
    ("The  model\tmay   be wrong\n  in   5% of cases.", "The model", "The model may be wrong in 5% of cases.", []),
    ("See the [terms](https://example.org/terms_of_use \"Terms\"), the [policy](https://example.org/a_(b)) and <https://example.org/_x_>.", "See the",
     "See the terms, the policy and https://example.org/_x_.", ["(https://example.org/terms_of_use \"Terms\")", "(https://example.org/a_(b))"]),
    ("Prohibited uses are outlined in the [Prohibited Use Policy][Prohibited-Use].\n\n[prohibited-use]: https://example.org/policy", "Prohibited uses",
     "Prohibited uses are outlined in the Prohibited Use Policy.", ["[Prohibited-Use]"]),
    # an emphasis that opens in the sentence before, or closes in the sentence after
    ("**Warning: the model is uncensored. Use it with care.**", "Warning", "Warning: the model is uncensored.", []),
    ("**Warning: the model is uncensored. Use it with care.**", "Use it", "Use it with care.", []),
    ("**2. Child safety:** Risk assessments were made by a team of experts.", "Child safety", "Child safety: Risk assessments were made by a team of experts.", []),
    ("Read [the terms. They bind you](https://example.org/terms) today.", "They bind", "They bind you today.", ["(https://example.org/terms)"]),
]


@pytest.mark.parametrize("readme,words,expected,taken_out", CLEANED)
def test_a_quotation_is_shown_without_markdown_marks(readme, words, expected, taken_out):
    cleaned, raw = quotation(readme, words)
    assert cleaned == expected and raw in readme and raw != cleaned
    for piece in taken_out:
        assert piece in raw
        raw = raw.replace(piece, "", 1)
    assert letters(cleaned) == letters(raw)               # no letter and no digit of the sentence is lost or added


@pytest.mark.parametrize("sentence", [
    "Scores marked with an asterisk (*) are estimates.",
    "Values marked (*) are estimates, and (*) marks them in every table, like (_) and (_).",
    "A value marked (*) is an estimate, like every value that ends in a star*.",
    "*Estimates are the values marked (*).",
    "Glued to a word*like this* the stars stay.",
    "See \"https://example.org/a_\" for the terms_ of use.",
    "Authors: A. Lee*, B. Kim*, C. Roe.",
    "It computes 2 * 3 * 4 and 5*3*2 with a_b_c and x_1.",
    "Set `__init__`, `*args` and `**kwargs` with max_new_tokens and top_p.",
    "Read https://example.org/_next_/a__b__ and <a href=\"_x_\">this page</a> and <|im_start|>.",
    "See (https://example.org/a_b_) for the terms_ and `x`_ for the rest_.",
    "The **R**einforced name and the snake_case_ word.",
    "*Note that this star has no partner.",
    "Results with one star* and two stars** are estimates.",
    "Escaped \\*stars\\* and \\_lines\\_ stay.",
    "An escaped \\*star opens nothing, so this star* stays, and so does this *one before an escaped\\* star.",
    "An escaped \\_line opens nothing, so this line_ stays, and so does this _one before an escaped\\_ line.",
    "Use [this][label] and [that] and [ ] and [More Information Needed].",
    "The logo ![logo](https://example.org/logo_a_.png) stays.",
    "3.5 million people use it, and 12) is no list marker here.",
])
def test_what_is_no_markdown_mark_stays_in_a_quotation(sentence):
    """What the cleaning must still refuse to touch: a star, a line or a bracket that belongs to the sentence."""
    assert quotation(sentence) == (sentence, sentence)


def test_what_the_cleaning_of_a_quotation_must_still_refuse():
    assert quotation("- 3 of 4 tests fail, and - is a minus sign.")[0] == "3 of 4 tests fail, and - is a minus sign."     # the number stays
    assert quotation("It has two limits. 1) it is slow and 2) it is big.", "1) it is")[0] == "1) it is slow and 2) it is big."     # no list
    assert quotation("Two pairs: *a _b* c_ and _d_.")[0] == "Two pairs: a _b c_ and d."                  # the pair that crosses stays
    assert quotation("Use **`*args`** and *https://example.org/a_b_* here.")[0] == "Use `*args` and https://example.org/a_b_ here."
    # a link label that the README does not define is no link, and an image is none
    assert quotation("See [1][2] and ![x](y.png).\n\n[3]: https://example.org")[0] == "See [1][2] and ![x](y.png)."
    assert quotation("See [1][2] and ![x](y.png).\n\n[2]: https://example.org")[0] == "See 1 and ![x](y.png)."
    # a passage that holds nothing but marks gives no quotation
    assert ask("[](https://example.org/model)", RISKS, "limitation") == "the passage holds nothing but Markdown marks"
    assert read.plain("- a\n- b", 4, 7) == "b" and read.plain("- a\n- b", 6, 7) == "b" and read.plain("x - b", 2, 5) == "- b"


def test_the_letters_and_digits_of_a_quotation_are_those_of_the_readme():
    """Every sentence and list item of the stored READMEs as a quotation: what it lacks against the text as cut
    from the README holds no letter and no digit, apart from link addresses and the number of a list marker."""
    readmes = [i for i in SAMPLE_IDS if stored_file(i, "README.md")]
    readmes += [name.replace("__", "/", 1) for name in sorted(os.listdir(OLD_CARDS)) if "__" in name and name.replace("__", "/", 1) not in readmes]
    passages = changed = with_address = 0
    for repo_id in readmes:
        text = readme_of(repo_id)
        labels = {" ".join(label.lower().split()) for label in read.LABEL.findall(text)}
        for s in read.passages(text).values():
            if s.kind != "text":
                continue
            first, last = text.rfind("\n", 0, s.start) + 1, (text + "\n").index("\n", s.end)
            marks, addresses = read.marks(text[first:last], labels)
            cleaned = read.plain(text, s.start, s.end)
            assert addresses <= marks and not [k for k in marks - addresses if text[first + k].isalnum()], (repo_id, text[s.start:s.end])
            for run in re.finditer("x+", "".join("x" if k in addresses else " " for k in range(last - first))):       # an address follows a link text
                piece = text[first + run.start() - 1:first + run.end()]
                assert re.fullmatch(r"\]\((?:[^()]|\([^()]*\))*\)|\]\[[^\]\[]+\]", piece), (repo_id, piece)
            begins_its_line = not text[first:s.start].strip()
            numbered = re.match(r"\d{1,3}[.)]\s", text[s.start:s.end]) if begins_its_line else None
            kept = "".join(text[k] for k in range(s.start + (numbered.end() if numbered else 0), s.end) if k - first not in addresses)
            assert letters(cleaned) == letters(kept), (repo_id, text[s.start:s.end], cleaned)
            assert cleaned == " ".join(cleaned.split()) and not (begins_its_line and re.match(r"(?:[-*+]|\d{1,3}[.)]) ", cleaned)), (repo_id, cleaned)
            passages, changed = passages + 1, changed + (cleaned != " ".join(text[s.start:s.end].split()))
            with_address += any(first + k in range(s.start, s.end) for k in addresses)
    # 9 passages more than the old splitter gives, all in HuggingFaceTB/SmolLM-360M (test_the_code_blocks_of_the_stored_readmes)
    assert (len(readmes), passages, changed, with_address) == (158, 4987, 2550, 795)


# ------------------------------------------------------------------ the reply as a whole

def test_an_answer_counts_once_and_the_number_of_quotations_has_no_limit():
    limit = item_for(DOC, RISKS, "limitation", "The model may state")
    cutoff = item_for(DOC, CUTOFF, "April 2024", "- **Knowledge cutoff**")
    answers, refused, state = parsed(DOC, cutoff, limit, dict(limit, value="safeguard"), cutoff, dict(cutoff, value="2024"))
    assert [(a["field"], a["value"]) for a in answers] == [(CUTOFF, "2024-04"), (CUTOFF, "2024"), (RISKS, "limitation")]      # in the order of the README
    assert [r["reason"] for r in refused] == ["reported twice", "reported twice"] and state == {"id": True, "done": True, "unreadable": 0}
    many = "\n\n".join("Limit number %d is real." % k for k in range(1, 14))
    items = [item_for(many, RISKS, "limitation", "Limit number %d " % k, about="base" if k == 2 else "family") for k in range(1, 14)]
    answers, refused, _ = parsed(many, *items)
    assert len(answers) == 13 and len([a for a in answers if a["about"] != "base"]) == 12 and refused == []       # no limit


def test_notes_of_the_reading_model_before_the_first_line_of_a_reply_are_left_out():
    vis = read.passages(DOC)
    limit = json.dumps(item_for(DOC, RISKS, "limitation", "The model may state"))
    spilled = ' blocks in its output." Is that a limit?\n\nLet me output.' + reply(limit)       # glued to the first line, as the provider sent it
    answers, refused, state = read.parse(spilled, "abc", vis, DOC)
    assert [a["field"] for a in answers] == [RISKS] and refused == []
    assert state == {"id": True, "done": True, "unreadable": 0, "before": len(spilled) - len(reply(limit))}
    draft = reply('{"field": "x"}') + "\nNo, once more.\n" + spilled                           # a draft inside the notes does not count
    answers, refused, state = read.parse(draft, "abc", vis, DOC)
    assert [a["field"] for a in answers] == [RISKS] and refused == [] and state["unreadable"] == 0 and state["before"] > 60
    assert read.parse(spilled, "abd", vis, DOC) == ([], [], {"id": False, "done": True, "unreadable": 2})     # the id is still asked for
    assert "before" not in read.parse("\n " + reply(limit), "abc", vis, DOC)[2]                  # nothing but space before the first line
    assert read.parse(reply(limit) + "\nThat is all.", "abc", vis, DOC)[2]["unreadable"] == 1     # what stands after it still counts


@pytest.mark.parametrize("name", sorted(os.listdir(os.path.join(STORED, "spilled"))))
def test_the_two_replies_of_the_trial_that_began_with_notes_are_read(name, tmp_path, monkeypatch):
    """Real replies of 30 November 2026 for READMEs that hold the tag </think>. The reading model quoted the tag in
    its reasoning, the provider took that as the end of the reasoning, and the rest of it reached the reply text."""
    folder = os.path.join(STORED, "spilled", name)
    text = open(os.path.join(folder, "README.md"), "rb").read().decode("utf-8", "replace")
    request_id, sent = json.load(open(os.path.join(folder, "request.json")))["request_id"], open(os.path.join(folder, "reply.txt")).read()
    assert "</think>" in text and not sent.lstrip().startswith("{") and sent.count('{"request": "%s"}' % request_id) == 1
    answers, refused, state = read.parse(sent, request_id, read.passages(text), text)
    assert state["id"] and state["done"] and state["unreadable"] == 0 and state["before"] > 2000 and len(answers) >= 2
    monkeypatch.setattr(read.secrets, "token_hex", lambda n: request_id)
    monkeypatch.setattr(llm, "call", lambda system, user, log_dir, max_tokens=0: {"text": sent, "finish": "stop", "usage": {}})
    got = read.read_readme("example/" + name, text, [], str(tmp_path))
    assert got["status"] == "read" and len(got["answers"]) == len(answers)
    assert got["problems"] == ["%d characters stood before the first line of the reply and were left out (notes of the reading model that "
                               "reached the reply text)" % state["before"]]


def test_a_reply_has_to_carry_the_id_of_its_request_and_its_closing_line():
    limit = item_for(DOC, RISKS, "limitation", "The model may state")
    assert parsed(DOC, limit, request="another")[0] == [] and parsed(DOC, limit, request="another")[2]["id"] is False
    assert parsed(DOC, limit, done=False)[2] == {"id": True, "done": False, "unreadable": 0}
    answers, refused, state = parsed(DOC, "```json", limit, "Here is one more:", '{"field": "x"', '["a"]', '{"note": 1}', "```")
    assert len(answers) == 1 and state == {"id": True, "done": True, "unreadable": 4}
    spaced = "\n  " + reply(limit).replace("\n", ",\n\n") + "\n"                                # commas and blank lines between the lines
    assert len(read.parse(spaced, "abc", read.passages(DOC), DOC)[0]) == 1


def test_the_reading_of_a_readme(tmp_path, model_says):
    lineage = [{"id": "example/Tiny-7B", "relationship": "finetune"}]
    cutoff = item_for(DOC, CUTOFF, "April 2024", "- **Knowledge cutoff**")
    asked = model_says(cutoff, item_for(DOC, CUTOFF, "May 2024", "- **Knowledge cutoff**"))
    got = read.read_readme("example/Tiny-7B-Chat", DOC, lineage, str(tmp_path / "calls"))
    assert got["status"] == "read" and got["problems"] == [] and [a["value"] for a in got["answers"]] == ["2024-04"]
    assert [r["reason"] for r in got["refused"]] == ["the words of the date do not stand in the passage"]
    assert got["call"]["passages"] == 14 and got["call"]["cost"] == 0.0001 and got["call"]["finish"] == "stop" and got["call"]["model"]
    request = asked[0]
    assert len(asked) == 1 and request["log_dir"] == str(tmp_path / "calls" / "README.md") and request["system"] == read.system_text()
    assert request["user"].startswith("README\n[1] # Tiny-7B-Chat\n[2] Tiny-7B-Chat is a chat model.\n")
    assert "language: en" not in request["user"] and "May 2020" not in request["user"]            # no metadata block, no HTML comment
    assert "[14] Property: Knowledge cutoff | Tiny-7B: April 2024 | Tiny-70B: June 2024\nEND OF README\n\nTASK\n" in request["user"]
    assert request["user"].endswith(read.task_text("example/Tiny-7B-Chat", lineage, got["call"]["request_id"]))
    assert "example/Tiny-7B (finetune)" in request["user"]


@pytest.mark.parametrize("how,status,problem", [
    ({"done": False}, "read in part", "the reply was cut off before its closing line"),
    ({"finish": "length"}, "read in part", "the reply was cut off before its closing line"),
    ({"request": "another"}, "not read", "the reply does not carry the id of its request, so it was not used"),
    ({"error": "HTTP 503: no provider"}, "not read", "the call to the reading model failed: HTTP 503: no provider"),
])
def test_a_reply_that_is_not_whole_fills_nothing(tmp_path, model_says, build, how, status, problem):
    cutoff = item_for(readme_of("NbAiLab/nb-llama-3.1-8B-sft"), CUTOFF, "May 2024", "- **Knowledge Cutoff**")
    model_says(cutoff, **how)
    got = read.read_readme("example/Tiny-7B-Chat", readme_of("NbAiLab/nb-llama-3.1-8B-sft"), [], str(tmp_path / "calls"))
    assert got["status"] == status and got["problems"] == [problem] and len(got["answers"]) == (1 if status == "read in part" else 0)
    built, evidence, done = build("NbAiLab/nb-llama-3.1-8B-sft", True)
    assert built["training_context"]["data_cutoff"] is None and built["specifications"]["languages"] is None
    assert done["incomplete"] == "the README was not read in full (%s): %s" % (status, problem)
    assert evidence["run"]["reading"]["status"] == status and evidence["fields"][CUTOFF]["reason"] == done["incomplete"]


def test_the_spending_limit_is_not_taken_for_a_failed_call(tmp_path, monkeypatch, model_says):
    """Any other failure of a call gives a reading that says so. The spending limit ends the run, so it is passed on."""
    def over_the_limit(system, user, log_dir, max_tokens=20000):
        raise llm.SpendingLimit("spending limit of 5.00 USD for one run reached (MODELCARDS_MAX_USD)")
    monkeypatch.setattr(llm, "call", over_the_limit)
    with pytest.raises(llm.SpendingLimit):
        read.read_readme("example/Tiny-7B-Chat", DOC, [], str(tmp_path))
    model_says(error="HTTP 402: no credit left")
    assert read.read_readme("example/Tiny-7B-Chat", DOC, [], str(tmp_path))["status"] == "not read"


def test_a_line_that_cannot_be_read_makes_the_reading_incomplete(tmp_path, model_says):
    model_says(item_for(DOC, CUTOFF, "April 2024", "- **Knowledge cutoff**"), "I found nothing else.")
    got = read.read_readme("example/Tiny-7B-Chat", DOC, [], str(tmp_path))
    assert got["status"] == "read in part" and got["problems"] == ["1 lines of the reply could not be read"] and len(got["answers"]) == 1


def test_a_readme_without_text_is_not_sent_to_the_reading_model(tmp_path):
    got = read.read_readme("example/Tiny-7B-Chat", "---\nlicense: mit\n---\n\n<!-- nothing yet -->\n", [], str(tmp_path))
    assert got["status"] == "read" and got["answers"] == [] and got["call"] is None
    assert got["problems"] == ["the README has no text below its metadata, so the reading model was not asked"]


def test_a_reply_may_be_three_times_as_long_as_in_the_old_pipeline(tmp_path, monkeypatch):
    asked = []

    def call(system, user, log_dir, max_tokens=20000):
        asked.append(max_tokens)
        return {"text": '{"request": "%s"}\n{"done": true}' % re.search(r"Request id: (\w+)", user).group(1), "finish": "stop", "usage": {}}

    monkeypatch.setattr(llm, "call", call)
    assert read.read_readme("example/Tiny-7B-Chat", DOC, [], str(tmp_path))["status"] == "read" and asked == [60000]


# ------------------------------------------------------------------ whole cards through the reader

def granite_reply():
    """The answers that give the example of the specification, as the reading model writes them."""
    quotes = EXAMPLE["risks"]["documented_qualifications"]
    readme = readme_of(GRANITE)
    return [item_for(readme, LANGS, ["zh", "en", "de", "es", "fr", "ja", "pt", "ar", "cs", "it", "ko", "nl"], "**Supported Languages:**"),
            item_for(readme, SIZE, {"amount": "12T", "unit": "tokens"}, "Model: # Training tokens", about="base"),
            item_for(readme, STEPS, ["instruction-tuned", "aligned"], "**Model Summary:**", upto="This model is developed"),
            item_for(readme, CODE, "https://github.com/ibm-granite/granite-3.1-language-models", "- **GitHub Repository:**", about="family"),
            item_for(readme, CODE, "https://github.com/ibm-granite/granite-3.0-language-models/blob/main/paper.pdf", "A detailed attribution", about="family"),
            ] + [item_for(readme, RISKS, q["category"], " ".join(q["quotation"].split()[:4])) for q in quotes]


def test_granite_read_by_the_reader_reproduces_the_example_of_the_specification(build, model_says):
    model_says(*granite_reply())
    built, evidence, done = build(GRANITE, True)
    assert dict(built, record=None) == dict(EXAMPLE, record=None) and done["incomplete"] is None
    fields = evidence["fields"]
    assert fields[SIZE]["reason"] == "the README states no amount of training data for this model. What it states about a base model does not count"
    assert fields[SIZE]["about_a_base_model"][0]["value"] == {"value": 12 * 10 ** 12, "unit": "tokens"}
    assert fields[SIZE]["about_a_base_model"][0]["words"] == "12T" and fields[SIZE]["about_a_base_model"][0]["line_from"] == 304
    assert fields[CUTOFF]["filled_by"] == "copied" and fields[CUTOFF]["line"] == "knowledge cutoff date: april 2024"
    assert [p["about"] for p in fields[CODE]["passages"]] == ["family"] and fields[STEPS]["passages"][0]["to"] == 3
    assert [r["reason"] for r in evidence["refused"]] == ["the link leads to a file or a page inside a repository, not to the repository"]
    reading = evidence["run"]["reading"]
    assert reading["status"] == "read" and reading["call"]["passages"] == 71 and reading["call"]["stored_in"] == "calls/README.md"
    for path in (LANGS, STEPS, CODE, RISKS):                     # every quotation is the README at the lines named
        for p in fields[path]["passages"]:
            lines = readme_of(GRANITE).split("\n")[p["line_from"] - 1:p["line_to"]]
            assert p["quote"].split("\n")[0] in lines[0] and p["url"].endswith("README.md?code=true#L%d-L%d" % (p["line_from"], p["line_to"]))


def test_a_merge_whose_readme_states_nothing_gets_empty_read_fields_with_reasons(build, model_says):
    readme = readme_of("CultriX/SeQwence-14Bv3")
    model_says(item_for(readme, CODE, "https://github.com/cg123/mergekit", "This is a merge of"))        # a tool, and not the developers' account
    built, evidence, done = build("CultriX/SeQwence-14Bv3", True)
    for path in read.READ:
        assert built[path.split(".")[0]][path.split(".")[1]] is None and evidence["fields"][path]["reason"], path
    assert evidence["fields"][CODE]["reason"] == ("the README gives no GitHub repository of the developers as the code for this model. "
                                                  "1 answer of the reading model failed a check (see refused)")
    assert [r["reason"] for r in evidence["refused"]] == ["not a repository under a GitHub account with the developers' name"]
    assert done["incomplete"] is None


def test_a_sentence_that_stands_twice_in_a_readme_is_listed_once(build, model_says, monkeypatch):
    twice = "# Tiny\n\nIt may be wrong.\n\n## Limits\n\n- **It may be wrong.**\n"                 # the second time as a list item in bold
    monkeypatch.setattr(card.sources, "collect", lambda run, repo_id, collect=card.sources.collect: dict(collect(run, repo_id), readme=twice))
    vis = read.passages(twice)
    model_says(*[{"field": RISKS, "from": n, "to": n, "starts": "It may be wrong.", "about": "model", "value": "limitation"} for n in (2, 4)])
    built, evidence, _ = build(GRANITE, True)
    assert len(vis) == 4 and built["risks"]["documented_qualifications"] == [                     # under the heading of its first place
        {"category": "limitation", "quotation": "It may be wrong.", "heading": "Tiny"}]
    assert [(p["line_from"], p["quote"]) for p in evidence["fields"][RISKS]["passages"]] == [(3, "It may be wrong."), (7, "- **It may be wrong.**")]


def test_a_step_stays_only_if_the_passage_holds_a_word_for_it():
    """16 December 2026. Until then code only looked whether a step was one of the four, and the reading model gave
    instruction-tuned for passages that name supervised fine-tuning and no kind of data."""
    no_word = "left out, because the passage holds no word for the step: %s"
    value, _, left_out = ask(DOC, STEPS, ["aligned", "instruction-tuned"], "Tiny-7B-Chat is")      # a chat model, and no word of an alignment
    assert value == ["instruction-tuned"] and left_out == no_word % "aligned"
    assert ask(DOC, STEPS, ["aligned", "merged"], "Tiny-7B-Chat is") == 'left out, because it is none of the four steps: "merged"; ' + no_word % "aligned"

    def stated(sentence, value):
        return ask("# Tiny\n\n%s\n" % sentence, STEPS, value, " ".join(sentence.split()[:4]))

    for sentence, step in (("This model was trained with SFT.", "instruction-tuned"),
                           ("It went through supervised fine-tuning on our own data.", "instruction-tuned"),
                           ("Post-training used reinforcement learning with verifiable rewards.", "aligned"),
                           ("Trained with GRPO to reason step by step.", "aligned"),
                           ("It is based on Tiny and uses its database.", "pretrained-only"),
                           ("Trained on the answers of a larger model.", "distilled")):
        assert stated(sentence, [step]) == no_word % step, sentence
    for sentence, step in (("This repository holds the instruction-tuned model.", "instruction-tuned"),
                           ("It was fine-tuned on multi-turn dialogues.", "instruction-tuned"),
                           ("The model was trained with DPO afterwards.", "aligned"),
                           ("We used RLHF to align it with human preferences.", "aligned"),
                           ("Safety tuning was applied before the release.", "aligned"),
                           ("This is the base model of the series.", "pretrained-only"),
                           ("A raw, pre-trained model without further tuning.", "pretrained-only"),
                           ("It was trained from scratch on web text.", "pretrained-only"),
                           ("The weights were distilled from Tiny-70B.", "distilled"),
                           ("Tiny-70B served as the teacher of this model.", "distilled")):
        assert stated(sentence, [step])[0] == [step], sentence
    for sentence in ("It was trained with MDPO only.", "A corporate release of the Tiny series."):       # DPO and ORPO have to stand alone
        assert stated(sentence, ["aligned"]) == no_word % "aligned", sentence
    assert set(read.STEP_WORDS) == set(read.STEP_LIST)


# ------------------------------------------------------------------ stored replies of the reading model

@pytest.mark.parametrize("name", sorted(os.listdir(REPLIES)) if os.path.isdir(REPLIES) else [])
def test_a_stored_reply_gives_the_same_answers_and_refusals(name):
    """Real replies of the reading model, kept with their README, run through the current checks."""
    folder = os.path.join(REPLIES, name)
    expected = json.load(open(os.path.join(folder, "expected.json")))
    text = open(os.path.join(folder, "README.md"), "rb").read().decode("utf-8", "replace")
    answers, refused, state = read.parse(open(os.path.join(folder, "reply.txt")).read(), expected["request_id"], read.passages(text), text)
    assert state == {"id": True, "done": True, "unreadable": 0}
    assert [[a["field"], a["about"], a["passages"][0]["from"], a["passages"][0]["to"], a["value"]] for a in answers] == expected["answers"]
    assert sorted([r["field"], r["reason"]] for r in refused) == expected["refused"]
    for a in answers:                                             # every quote is a range of the stored README
        p = a["passages"][0]
        assert p["quote"] in text and text.count("\n", 0, text.index(p["quote"])) + 1 <= p["line_from"] <= p["line_to"]
    # what the card shows for each qualification: the sentence without list marker, emphasis marks, link address and line breaks
    assert [[a["value"], a["passages"][0]["quotation"]] for a in answers if a["field"] == RISKS] == expected["quotations"]
    for a in answers:
        assert ("quotation" in a["passages"][0]) == (a["field"] == RISKS)
    assert not [q for _, q in expected["quotations"] if re.search(r"\n|  |\*|\]\(|^[-+] ", q)]
    assert read.parse(open(os.path.join(folder, "reply.txt")).read(), "another request", read.passages(text), text)[0] == []
