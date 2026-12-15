"""links.tech_report, filled by code alone.

A paper goes on the card if the README names it and the paper's own text names the model: the exact
name of the repository, with space, hyphen or underscore between its parts, and not as the beginning
of a longer name (modelcards.names.names_model). The name is searched once more without the leading
parts that only repeat the organisation. No model judges anything, and no paper is searched for by name.
Only arXiv papers are fetched. A paper that cannot be fetched is listed with the reason, and card.py
then reports the card as incomplete.
"""
import hashlib
import os
import re
import subprocess
import tempfile
from datetime import datetime, timezone

from . import names, web
from .facts import empty

ARXIV = re.compile(r"(?:arxiv\.org/(?:abs|pdf|html)/|huggingface\.co/papers/|arxiv:\s*|eprint\s*=\s*[{\"]\s*)(\d{4}\.\d{4,5})", re.I)
FRONT_MATTER = re.compile(r"\A\ufeff?---[ \t]*\r?\n.*?\n---[ \t]*(?:\r?\n|\Z)", re.S)
COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)


def arxiv_ids(readme):
    """Every arXiv id the README names, in the order of the text: in a link to arXiv (abs, pdf or html) or to the
    page of the paper on Hugging Face (huggingface.co/papers), after 'arXiv:' or in an eprint entry.
    Code blocks count. The metadata block and HTML comments do not."""
    return list(dict.fromkeys(ARXIV.findall(COMMENT.sub(" ", FRONT_MATTER.sub("", readme)))))


def utc(stamp):
    """A time as the cache of the old pipeline writes it ('2026-11-23T03:08:42+0100'), in UTC and in the form of
    every other time ('2026-11-23T02:08:42Z'). None if the cache holds no time for the file."""
    try:
        return datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%S%z").astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return None


def text(arxiv_id):
    """(text of the paper converted by pdftotext, {sha256 of the PDF, time it was fetched}). The PDF comes through
    the cache of the old pipeline, so a paper is fetched from arXiv once."""
    url = "https://arxiv.org/pdf/" + arxiv_id
    data = web.get(url, pause=3.0)
    if not data.startswith(b"%PDF"):
        raise web.FetchError("arXiv did not return a PDF (%s)" % url)
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "p.pdf")
        with open(pdf, "wb") as f:
            f.write(data)
        done = subprocess.run(["pdftotext", "-enc", "UTF-8", "-q", pdf, "-"], capture_output=True, timeout=180)
    if done.returncode != 0 or not done.stdout.strip():
        raise web.FetchError("pdftotext could not read the PDF (%s)" % url)
    return done.stdout.decode("utf-8", "replace"), {"sha256_of_pdf": hashlib.sha256(data).hexdigest(), "fetched_at": utc(web.fetched_at(url))}


def without_organisation(repo_id):
    """The repository name without its leading parts that only repeat the organisation, or None if there is no
    such part. None also if what is left does not begin with a letter: a version or a size alone is no name,
    and other developers' models end in the same words."""
    org, _, name = repo_id.rpartition("/")
    parts = [p for p in re.split(r"[-_\s]+", name) if p]
    skip = 0
    while skip < len(parts) - 1 and parts[skip].lower() in names.parts(org):
        skip += 1
    return "-".join(parts[skip:]) if skip and parts[skip][0].isalpha() else None


def named(paper_text, repo_id):
    """How the paper's text names the model: (the words as they stand there, which search found them), or None."""
    for search, name in (("exact name of the repository", repo_id),
                         ("name of the repository without the part that repeats the organisation", without_organisation(repo_id))):
        at = names.names_model(paper_text, name) if name else None
        if at:
            return paper_text[at[0]:at[1]], search
    return None


def tech_report(readme, repo_id, text_of=text):
    """Returns (entry of links.tech_report, documents, {file name: paper text} of the papers on the card)."""
    ids = arxiv_ids(readme)
    if not ids or not names.searchable(repo_id):
        return empty("the name of the model is too short to be searched for in a paper" if ids else "the README names no arXiv paper"), [], {}
    found, documents, kept = [], [], {}
    for arxiv_id in ids:
        entry = {"name": "arxiv-%s.txt" % arxiv_id, "url": "https://arxiv.org/abs/" + arxiv_id}
        try:
            paper_text, about_pdf = text_of(arxiv_id)
        except (web.FetchError, OSError, subprocess.SubprocessError) as e:
            documents.append(dict(entry, status="could not be fetched: %s" % e))
            continue
        hit = named(paper_text, repo_id)
        documents.append(dict(entry, status="names the model" if hit else "does not name the model", **about_pdf))
        if hit:
            found.append({"arxiv_id": arxiv_id, "url": entry["url"], "named_as": hit[0], "search": hit[1]})
            kept[entry["name"]] = paper_text
    failed = [d["name"] for d in documents if d["status"].startswith("could not")]
    notes = {"could_not_be_fetched": failed} if failed else {}
    if found:
        return dict({"value": [f["url"] for f in found], "filled_by": "checked", "papers": found}, **notes), documents, kept
    reason = "none of the %d arXiv papers that the README names holds the name of the model" % len(ids)
    if failed:
        reason = "the README names %d arXiv papers. %d could not be fetched, and none of the others holds the name of the model" % (
            len(ids), len(failed))
    return empty(reason, **notes), documents, kept
