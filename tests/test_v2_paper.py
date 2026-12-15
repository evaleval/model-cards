"""links.tech_report: which papers a README names, and when a paper's text names the model."""
import hashlib
import subprocess

import pytest

from conftest import GRANITE, SAMPLE_IDS, paper_text, readme_of, stored_file
from modelcards import paper, web

# The 12 pairs of the test of 30 November in which the paper's own text names the model.
OWN_PAPERS = {
    "deepseek-ai/DeepSeek-OCR-2": "2601.20552", "R-I-S-E/RISE-Judge-Qwen2.5-7B": "2502.11689", "zai-org/GLM-4.6V-Flash": "2507.01006",
    "lightonai/LightOnOCR-2-1B": "2601.14251", "swiss-ai/Apertus-8B-Instruct-2509": "2509.14233", "moonshotai/Kimi-K2.5": "2602.02276",
    "nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-NVFP4-QAD": "2511.03929", "allenai/OLMo-2-0325-32B-Instruct": "2501.00656",
    "BSC-LT/salamandra-7b": "2502.08489", "microsoft/Phi-3.5-MoE-instruct": "2407.13833", "EleutherAI/pythia-6.9b": "2304.01373",
    "LGAI-EXAONE/EXAONE-3.0-7.8B-Instruct": "2408.03541"}
# The pairs that are found only because a link to the page of a paper on Hugging Face counts too. That test did not have them.
ONLY_BY_A_LINK_TO_HUGGING_FACE = {
    ("JayHyeon/Qwen_0.5-rDPO_5e-7-3ep_0vpo_const_0.1", "2305.18290"), ("JayHyeon/Qwen_0.5-VIPO_5e-7-1ep_0alp_0lam", "2305.18290"),
    ("JayHyeon/Qwen2.5-0.5B-SFT-2e-5-2ep-MDPO_7e-7-3ep_0alp_0lam", "2305.18290"), ("winglian/Llama-3-8b-64k-PoSE", "2309.10400")}
WITH_README = [i for i in SAMPLE_IDS if stored_file(i, "README.md")]


def test_where_a_readme_names_a_paper():
    readme = "\n".join([
        "---", "tags:", "- arxiv:1111.11111", "---",
        "See [the paper](https://arxiv.org/abs/2407.13833v2) and https://arxiv.org/pdf/2408.03541.",
        "Cite as arXiv: 2502.08489 or arXiv:2304.01373.",
        "```bibtex", "@misc{x, eprint = {2501.00656}, archivePrefix = {arXiv}}", "@misc{y, eprint=\"2509.14233\"}", "```",
        "<!-- template: https://arxiv.org/abs/0000.00000 -->",
        "Again https://arxiv.org/abs/2407.13833. DOI 10.1000/2222.22222 and version 2024.12345 are no arXiv ids.",
        "<!-- an open comment at the end https://arxiv.org/abs/3333.33333"])
    assert paper.arxiv_ids(readme) == ["2407.13833", "2408.03541", "2502.08489", "2304.01373", "2501.00656", "2509.14233"]
    assert paper.arxiv_ids(readme.replace("\n", "\r\n")) == paper.arxiv_ids(readme)       # four sampled READMEs have such line ends
    assert paper.arxiv_ids("No metadata block.\n---\nhttps://arxiv.org/abs/2407.13833\n---\n") == ["2407.13833"]


def test_a_link_to_the_page_of_a_paper_names_it_too():
    readme = "\n".join([
        "Trained with [DPO](https://huggingface.co/papers/2305.18290), see https://arxiv.org/html/2309.10400v3 and",
        "[again](https://huggingface.co/papers/2305.18290) and HTTP://ARXIV.ORG/HTML/2304.01373.",
        # what is no link to a paper: other pages of Hugging Face, and the same paths on other hosts
        "https://huggingface.co/papers/trending https://huggingface.co/papers?date=2024.12345 https://huggingface.co/datasets/a/2024.12345",
        "https://huggingface.co/a/papers-2024.12345 https://example.org/papers/2222.22222 https://example.org/html/3333.33333",
        "https://huggingface.co/blog/2023.10101 https://huggingface.co/docs/5555.55555 https://huggingface.co/6666.66666",
        "https://arxiv.org/list/4444.44444 https://huggingface.co/papers/123.45678"])
    assert paper.arxiv_ids(readme) == ["2305.18290", "2309.10400", "2304.01373"]
    assert "https://huggingface.co/papers/2309.10400" in readme_of("winglian/Llama-3-8b-64k-PoSE")
    assert paper.arxiv_ids(readme_of("winglian/Llama-3-8b-64k-PoSE")) == ["2309.10400"]


def test_the_placeholder_in_the_granite_readme_stands_in_a_comment():
    assert "arxiv.org/abs/0000.00000" in readme_of(GRANITE)
    assert paper.arxiv_ids(readme_of(GRANITE)) == []
    entry, documents, kept = paper.tech_report(readme_of(GRANITE), GRANITE, paper_text)
    assert (entry["value"], entry["reason"], documents, kept) == (None, "the README names no arXiv paper", [], {})


def test_the_pairs_on_the_sample():
    pairs = [(i, a) for i in WITH_README for a in paper.arxiv_ids(readme_of(i))]
    assert len(pairs) == 109 and len({i for i, _ in pairs}) == 54 and len({a for _, a in pairs}) == 89
    known = [pair for pair in pairs if pair not in ONLY_BY_A_LINK_TO_HUGGING_FACE]          # the pairs of the test of 30 November
    assert len(known) == 105 and len({i for i, _ in known}) == 50 and len({a for _, a in known}) == 88
    named = {(i, a) for i, a in pairs if paper.named(paper_text(a)[0], i)}                  # the text of every paper is stored
    assert named == set(OWN_PAPERS.items())


def test_the_field_on_the_sample():
    filled = {}
    for i in WITH_README:
        entry, documents, kept = paper.tech_report(readme_of(i), i, paper_text)
        assert (entry["value"] is None) == bool(entry.get("reason"))
        assert len(documents) in (0, len(paper.arxiv_ids(readme_of(i))))
        if entry["value"]:
            filled[i] = entry["value"]
            assert list(kept) == ["arxiv-%s.txt" % OWN_PAPERS[i]]
    assert filled == {i: ["https://arxiv.org/abs/" + a] for i, a in OWN_PAPERS.items()}
    entry, documents, _ = paper.tech_report(readme_of("google/recurrentgemma-2b"), "google/recurrentgemma-2b", paper_text)
    assert entry["reason"] == "none of the 24 arXiv papers that the README names holds the name of the model"
    assert [d["status"] for d in documents] == ["does not name the model"] * 24


def test_how_a_paper_names_a_model():
    assert paper.named("We release Apertus-8B-Instruct-2509 today.", "swiss-ai/Apertus-8B-Instruct-2509") == \
        ("Apertus-8B-Instruct-2509", "exact name of the repository")
    assert paper.named("the apertus 8b_instruct 2509 model", "swiss-ai/Apertus-8B-Instruct-2509")[0] == "apertus 8b_instruct 2509"
    assert paper.named("We compare with Qwen2-72B-Instruct.", "Qwen/Qwen2-72B") is None            # the beginning of a longer name
    assert paper.named("We compare with Apertus-8B-Instruct.", "swiss-ai/Apertus-8B-Instruct-2509") is None
    assert paper.named("the Apertus family of models", "swiss-ai/Apertus-8B-Instruct-2509") is None
    assert paper.named("Phi-2 is small.", "microsoft/phi-2") is None                               # too short to be searched for
    hit = paper.named("weights of Nemotron-Nano-9B-v2 are public", "nvidia/NVIDIA-Nemotron-Nano-9B-v2")
    assert hit == ("Nemotron-Nano-9B-v2", "name of the repository without the part that repeats the organisation")


@pytest.mark.parametrize("repo_id,left", [
    ("nvidia/NVIDIA-Nemotron-Nano-9B-v2", "Nemotron-Nano-9B-v2"),
    ("tencent/Tencent-Hunyuan-Large", "Hunyuan-Large"),
    ("swiss-ai/Apertus-8B-Instruct-2509", None),                  # no part repeats the organisation
    ("mistralai/Mistral-7B-Instruct-v0.2", None),                 # mistral is not mistralai
    ("ibm-granite/granite-3.1-8b-instruct", None),                # 3.1-8b-instruct is no name
    ("LGAI-EXAONE/EXAONE-3.0-7.8B-Instruct", None),
    ("meta-llama/Meta-Llama-3.1-8B-Instruct", None),
    ("Qwen/Qwen-7B-Chat", None),
    ("nvidia/nvidia", None)])
def test_the_name_without_the_organisation(repo_id, left):
    assert paper.without_organisation(repo_id) == left


def test_a_version_and_a_size_alone_do_not_name_a_model():
    """What the second search must still refuse: the rest of a name that other developers' models end in."""
    other_models = "We compare with Llama-3.1-8B-Instruct, Llama 2 7B Chat and Solar 3.0 7.8B Instruct."
    for repo_id in ("ibm-granite/granite-3.1-8b-instruct", "Qwen/Qwen-7B-Chat", "LGAI-EXAONE/EXAONE-3.0-7.8B-Instruct"):
        assert paper.named(other_models, repo_id) is None
    assert paper.named("the Granite-3.1-8B-Instruct model", "ibm-granite/granite-3.1-8b-instruct")


def test_a_paper_that_cannot_be_fetched_is_listed_with_the_reason():
    def text_of(arxiv_id):
        if arxiv_id == "2311.03099":
            raise web.FetchError("HTTP 503 (https://arxiv.org/pdf/2311.03099)")
        return paper_text(arxiv_id)
    entry, documents, kept = paper.tech_report(readme_of("CultriX/SeQwence-14Bv3"), "CultriX/SeQwence-14Bv3", text_of)
    assert [d["status"] for d in documents] == ["could not be fetched: HTTP 503 (https://arxiv.org/pdf/2311.03099)", "does not name the model"]
    assert entry["value"] is None and kept == {} and entry["could_not_be_fetched"] == ["arxiv-2311.03099.txt"]
    assert entry["reason"] == "the README names 2 arXiv papers. 1 could not be fetched, and none of the others holds the name of the model"


@pytest.mark.parametrize("stamp,time", [
    ("2026-11-23T02:08:42+0000", "2026-11-23T02:08:42Z"), ("2026-11-23T03:08:42+0100", "2026-11-23T02:08:42Z"),
    ("2026-11-22T21:08:42-0500", "2026-11-23T02:08:42Z"), ("2026-12-31T23:30:00-0100", "2027-01-01T00:30:00Z"),
    ("", None), ("2026-11-23T02:08:42", None), ("23 November 2026", None)])      # without its distance to UTC a time is not known
def test_the_time_of_the_old_cache_is_written_in_utc(stamp, time):
    assert paper.utc(stamp) == time


def test_the_text_of_a_paper_comes_with_the_hash_of_its_pdf_and_the_time_in_utc(monkeypatch):
    """The path that fetches a paper, with stand-ins for arXiv, for the cache of the old pipeline and for pdftotext."""
    asked, pdf = [], b"%PDF-1.5 a paper"

    def converted(command, **how):
        assert command[:4] == ["pdftotext", "-enc", "UTF-8", "-q"] and open(command[4], "rb").read() == pdf
        return subprocess.CompletedProcess(command, 0, stdout="Tiny-7B-Chat is small.\fPage two".encode())

    monkeypatch.setattr(web, "get", lambda url, pause=0.0: asked.append((url, pause)) or pdf)
    monkeypatch.setattr(web, "fetched_at", lambda url: "2026-11-23T03:08:42+0100")
    monkeypatch.setattr(paper.subprocess, "run", converted)
    assert paper.text("2501.00001") == ("Tiny-7B-Chat is small.\fPage two", {
        "sha256_of_pdf": hashlib.sha256(pdf).hexdigest(), "fetched_at": "2026-11-23T02:08:42Z"})
    assert asked == [("https://arxiv.org/pdf/2501.00001", 3.0)]
    entry, documents, kept = paper.tech_report("See https://arxiv.org/abs/2501.00001.", "example/Tiny-7B-Chat")
    assert entry["value"] == ["https://arxiv.org/abs/2501.00001"] and list(kept) == ["arxiv-2501.00001.txt"]
    assert documents == [{"name": "arxiv-2501.00001.txt", "url": "https://arxiv.org/abs/2501.00001", "status": "names the model",
                          "sha256_of_pdf": hashlib.sha256(pdf).hexdigest(), "fetched_at": "2026-11-23T02:08:42Z"}]
    monkeypatch.setattr(paper.subprocess, "run", lambda command, **how: subprocess.CompletedProcess(command, 1, stdout=b""))
    with pytest.raises(web.FetchError) as e:
        paper.text("2501.00001")
    assert str(e.value) == "pdftotext could not read the PDF (https://arxiv.org/pdf/2501.00001)"
    monkeypatch.setattr(web, "get", lambda url, pause=0.0: b"<html>not found</html>")
    with pytest.raises(web.FetchError) as e:
        paper.text("2501.00001")
    assert str(e.value) == "arXiv did not return a PDF (https://arxiv.org/pdf/2501.00001)"


def test_no_paper_is_fetched_for_a_name_too_short_to_search():
    def text_of(arxiv_id):
        raise AssertionError("fetched")
    entry, documents, _ = paper.tech_report("See https://arxiv.org/abs/2407.13833.", "microsoft/phi-2", text_of)
    assert entry["reason"] == "the name of the model is too short to be searched for in a paper" and documents == []
