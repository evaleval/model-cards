"""The passage splitter. Each test names the property it protects."""
from modelcards.segment import render, segment, visible

README = """---
license: apache-2.0
extra_gated_prompt: "a very long licence text that is not documentation"
---
# Tiny-7B

Tiny-7B is a text model, e.g. for chat. It has 7.2B parameters. Wrap reasoning in <think> tags.

<!-- ## Citation
@misc{placeholder, author = {author 1}, title = {}}
-->

## Usage

```python
# print output
print("hi")
```

- **Developers:** Example Lab
-
Use the prompt format <s>[INST] question [/INST] answer</s> and 2**15 tokens, see `out[0]["text"]`.
- See <a href="https://example.org/repo">the code</a>

| Model | [MMLU][mmlu] | GSM8K |
|---|---|---|
| **Tiny-7B** | 61.0 | 55.5 |
| Tiny-70B | 80.1 | 90.2 |

<table>
<caption>Sizes</caption>
<tr><th>Category</th><th>Property</th><th>Tiny-7B</th><th>Tiny-70B</th></tr>
<tr><td rowspan="2">Limits</td><td style="color: black;">Context</td><td>8K</td><td>32K</td></tr>
<tr><td>Output</td><td>2K</td><td>4K</td></tr>
</table>

A paragraph that mentions the <table> tag in passing. And one more sentence after it.
"""
SEGS = segment(README, "markdown")
SHOWN = [s.shown for s in SEGS if s.n]


def test_every_passage_is_an_exact_range_of_the_stored_text():
    last = 0
    for s in SEGS:
        assert s.start >= last and README[s.start:s.end] == README[s.start:s.end].strip()
        last = s.end


def test_metadata_block_and_html_comments_are_not_shown():
    view = render(SEGS)
    assert "extra_gated_prompt" not in view      # September: licence text filled the reading window
    assert "author 1" not in view                # September: a commented-out template was published as the citation


def test_what_is_shown_keeps_tokens_and_symbols():
    # September deleted tokens such as <think> from the text the model read.
    assert any("<think>" in s for s in SHOWN)
    line = [s for s in SHOWN if "prompt format" in s][0]
    assert "<s>[INST] question [/INST] answer</s>" in line and "2**15" in line and 'out[0]["text"]' in line


def test_sentences_do_not_split_at_abbreviations_or_decimals():
    assert "Tiny-7B is a text model, e.g. for chat." in SHOWN and "It has 7.2B parameters." in SHOWN


def test_a_code_block_is_one_passage_shown_whole_and_its_comments_are_not_headings():
    code = [s for s in SEGS if s.kind == "code"]
    assert len(code) == 1 and code[0].shown == README[code[0].start:code[0].end] and "print output" in code[0].shown
    assert all("print output" not in h for s in SEGS for h in s.headings)


def test_an_empty_bullet_does_not_glue_the_next_paragraph_to_a_list_item():
    assert "- **Developers:** Example Lab" in SHOWN


def test_link_targets_stay_visible_in_text():
    assert "- See the code <https://example.org/repo>" in SHOWN


def test_table_rows_are_shown_with_their_column_headers_and_cells_are_plain_labels():
    rows = [s for s in SEGS if s.kind == "row"]
    assert "Model: Tiny-7B | MMLU: 61.0 | GSM8K: 55.5" in [s.shown for s in rows]      # '[MMLU][mmlu]' and '**' are markup of the cell
    assert rows[1].cells == ["Tiny-7B", "61.0", "55.5"] and rows[1].header == ["Model", "MMLU", "GSM8K"]
    assert README[rows[1].start:rows[1].end] == "| **Tiny-7B** | 61.0 | 55.5 |"         # the stored range is untouched


def test_merged_cells_of_an_html_table_stay_under_their_column_header():
    rows = [s for s in SEGS if s.kind == "row" and s.caption == "Sizes"]
    assert rows[2].shown == "Category: Limits | Property: Output | Tiny-7B: 2K | Tiny-70B: 4K"   # September could not read HTML tables


def test_a_mention_of_a_table_tag_hides_nothing():
    assert "And one more sentence after it." in SHOWN


def test_paper_text_keeps_page_numbers_and_hides_the_reference_list():
    paper = "Tiny Models\n\nAbstract\nWe present Tiny-7B. It is small.\n\f2 Training\n\nWe train on 1T tokens.\n\nF ILTERING\n\nReferences\nSmith 2020. A paper.\n\nA Details\nMore text.\n"
    vis = visible(segment(paper, "pdftext"))
    assert [s.page for s in vis.values() if "1T tokens" in s.shown] == [2]
    assert not any("Smith 2020" in s.shown for s in vis.values())
    assert [s.shown for s in vis.values() if s.kind == "heading"] == ["Abstract", "2 Training", "References", "A Details"]
    assert any("More text." in s.shown for s in vis.values())             # the appendix after the references is read again
