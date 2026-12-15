"""A second set of cards, in which the paper of a model may fill what its README left empty.

build(cards_dir, out_dir) writes every card of a folder of README cards once more, into a new folder. The papers
of a card are the ones on it (links.tech_report, with their text in sources). Each is read with one request to
the reading model, whole except for its list of references, for the five fields that are read from a README.
No other paper is read, and nothing is fetched. THE README LEADS: a field that has a value on the README card is
never changed, also not added to. A field that is empty there is filled from what the papers state, by the rules
that card.from_readme applies to a README. differences.md says what the papers state, next to the README card.

The cut of the list of references, the passages of a paper and the paragraph on papers come from the trial of
1 December 2026.
"""
import json
import os
import re
import secrets
import shutil

from . import card, llm, read
from .read import CODE, CUTOFF, LANGS, SIZE, STEPS
from .segment import PAPER_HEADING, PAPER_TITLES, Segment, clean, render, sentences, visible

FIVE = (LANGS, SIZE, CUTOFF, STEPS, CODE)                    # the fields a paper is read for
OUTCOMES = FILLED, SAME, OTHER, SEVERAL = ("filled from the paper", "the paper states the same", "the paper states another value, not applied",
                                           "the paper states several values, not applied")
# The reading model is told what it is told for a README, with the word paper, and the paragraph on papers before the form of a reply.
ON_PAPERS = read.told("paper")[0]
SYSTEM = "\n\n".join(read.told("system")[:-1] + [ON_PAPERS] + read.told("system")[-1:]).replace("README", "paper")
THE_TEXT = ("the README of that repository", "a paper that the README of that repository names and that names the model")

# ------------------------------------------------------------------ the list of references, which is not shown

YEAR = re.compile(r"(?<!\d)(?:19[5-9]\d|20[0-2]\d)[a-z]?(?!\d)")
SMALL_WORDS = {"the", "of", "and", "to", "in", "we", "is", "for", "that", "with", "on", "as", "are", "this", "by", "be", "from", "our",
               "a", "an", "it", "can", "which", "at", "or", "not", "was", "were", "has", "have", "these", "their", "than", "each"}
# How an entry begins: "[12]", "Amini, A.,", "J. Ainslie,", or two full names with a comma after each.
AUTHORS = re.compile(r"\[\d{1,3}\]|%s,\s(?:[A-Z]\.[\s-]?){1,3}(?:,|\s?[A-Z])|(?:[A-Z]\.[\s-]?){1,3}\s?%s,"
                     r"|[A-Z][a-z]+(?:\s[A-Z]\.)?\s%s,\s[A-Z][a-z]+(?:\s[A-Z]\.)?\s%s," % ((r"[A-Z][A-Za-z'’\-]+",) * 4))


def reference_like(block):
    """True if a block of the PDF text reads like entries of a list of references and not like sentences: it begins
    like an entry (AUTHORS) and carries a year or under a quarter of small words such as "the", or it carries a year
    and under a sixth of small words, or it is the names of a long list of authors."""
    t = " ".join(block.split())
    words = re.findall(r"[A-Za-z]+", t)
    if len(words) < 6:
        return False
    small = sum(w in SMALL_WORDS for w in words) / len(words)
    names = sum(w[0].isupper() for w in words) / len(words)
    begins = bool(AUTHORS.match(t))
    return ((begins and (bool(YEAR.search(t)) or small < 1 / 4)) or (bool(YEAR.search(t)) and small < 1 / 6)
            or (small < 0.05 and names >= 0.7 and t.count(",") >= 4))


def appendix_start(first, following=""):
    """True if the first line of a block is the heading of an appendix: the word itself, or a letter and a title.
    pdftotext often puts the letter and the title into two blocks, so the first line of the next block is looked at."""
    title = lambda line: bool(1 <= len(line.split()) <= 10 and line.split()[0][:1].isupper() and "," not in line and not YEAR.search(line)
                              and not line.rstrip().endswith("."))
    if len(first) > 80:
        return False
    if re.sub(r"[^a-z]", "", first.lower()).startswith(("appendix", "appendices", "supplementary", "supplemental")):
        return True
    if re.fullmatch(r"[A-Z]\.?", first):
        return title(following)
    words = first.split()
    return bool(re.fullmatch(r"[A-Z](?:\.\d+)?\.?", words[0]) and len(words) >= 2 and title(" ".join(words[1:])))


def reference_blocks(text, blocks):
    """The blocks that make a list of references: {index of a block: True for the whole block, False for all but its
    first line, which is the heading}. A list begins at a line that says only References or Bibliography, if entries
    follow it (in a table of contents none do). It runs on while blocks read like entries. What stands between two
    entries goes with it: page numbers, and the parts of an entry that a page break cut off. It ends at its last
    entry before the heading of an appendix, before three longer blocks in a row that are no entries, or at the end
    of the paper. Entries directly before the heading on its page belong to it too (a page with two columns)."""
    block = lambda k: text[blocks[k][0]:blocks[k][1]] if k < len(blocks) else ""
    first_line = lambda k: block(k).split("\n", 1)[0].strip()
    hidden, i = {}, 0
    while i < len(blocks):
        heading = first_line(i)
        i += 1
        if len(heading) > 40 or re.sub(r"[^a-z]", "", heading.lower()) not in ("references", "bibliography"):       # also "R EFERENCES"
            continue
        at = i - 1
        found, between, j = reference_like(block(at)[len(heading):]), [], i      # entries can stand in the block of the heading
        while j < len(blocks):
            if appendix_start(first_line(j), first_line(j + 1)):
                break
            if reference_like(block(j)):
                hidden.update({k: True for k in between + [j]})
                found, between = True, []
            else:
                between.append(j)
                if len([k for k in between if len(" ".join(block(k).split())) >= 60]) >= 3:
                    break
            j += 1
        if found:
            hidden[at] = False
            k = at - 1
            while k >= 0 and blocks[k][2] == blocks[at][2] and k not in hidden:
                t = " ".join(block(k).split())
                if not (AUTHORS.match(t) and YEAR.search(t) and reference_like(t)):
                    break
                hidden[k] = True
                k -= 1
        i = between[0] if between else j
    return hidden


# ------------------------------------------------------------------ the reading of one paper

def passages(paper_text):
    """The numbered passages of a paper as the reading model is shown them: {number: passage}. In the text that
    pdftotext gives, pages end at a form feed and blocks at a blank line. A block is split into sentences, and a first
    line that reads like a heading is a heading, as in modelcards.segment. The list of references is left out."""
    segs, heads, blocks, pos = [], [], [], 0
    for page, text in enumerate(paper_text.split("\f"), 1):
        blocks += [(pos + m.start(), pos + m.end(), page) for m in re.finditer(r"\S(?:.*\S)?(?:\n[ \t]*\S(?:.*\S)?)*", text)]
        pos += len(text) + 1
    hidden = reference_blocks(paper_text, blocks)
    for k, (a, b, page) in enumerate(blocks):
        first = paper_text[a:b].split("\n", 1)[0].strip()
        if hidden.get(k):
            continue
        if k in hidden or (len(first) <= 80 and (PAPER_HEADING.match(first) or first.lower() in PAPER_TITLES)):
            level = first.split()[0].count(".") + 1 if first[0].isdigit() else 1
            heads[:] = [(lv, t) for lv, t in heads if lv < level] + [(level, first)]
            segs.append(Segment(a, a + len(first), "heading", headings=tuple(t for _, t in heads), page=page))
            a = b if k in hidden else a + len(first)         # the heading of the list stays, the entries in its block do not
        for sa, sb in sentences(paper_text, a, b):
            sa = sb - len(paper_text[sa:sb].lstrip())         # the line break after a heading
            segs.append(Segment(sa, sb, "text", headings=tuple(t for _, t in heads), page=page))
    for s in segs:
        s.shown = clean(paper_text[s.start:s.end])
    for n, s in enumerate((s for s in segs if re.search(r"\w", s.shown)), 1):
        s.n = n
    return visible(segs)


def read_paper(repo_id, paper_text, lineage, log_dir):
    """One call for one paper. Returns what read.read_readme returns for a README, with the same checks of every
    answer (read.parse). If the spending limit of the reading model is reached, llm.SpendingLimit is raised."""
    vis, request_id = passages(paper_text), secrets.token_hex(4)
    bases = ", ".join("%s (%s)" % (b["id"], b["relationship"]) for b in lineage)
    note = read.told("lineage")[0].format(bases=bases) if bases else read.told("no lineage")[0]
    task = [read.told("task")[0].replace(*THE_TEXT).format(request_id=request_id, repo_id=repo_id, lineage=note)]
    task += ["- %s: %s" % (row["part"], row["told"].replace("README", "paper")) for row in read.asked() if row["part"] in FIVE]
    user = "PAPER\n%s\nEND OF PAPER\n\n%s" % (render(vis.values()), "\n".join(task))
    out = {"status": "read", "answers": [], "refused": [], "problems": [],
           "call": {"request_id": request_id, "model": llm.MODEL, "provider": llm.PROVIDER, "reasoning": llm.REASONING, "passages": len(vis),
                    "characters_of_the_paper": len(paper_text), "characters_sent": len(user), "stored_in": "calls/" + os.path.basename(log_dir)}}
    try:
        reply = llm.call(SYSTEM, user, log_dir, max_tokens=read.MAX_REPLY)
    except llm.SpendingLimit:
        raise
    except llm.LLMError as e:
        return dict(out, status="not read", problems=["the call to the reading model failed: %s" % e])
    out["call"].update({k: reply["usage"].get(k) for k in ("prompt_tokens", "completion_tokens", "cost")}, finish=reply["finish"])
    answers, refused, state = read.parse(reply["text"], request_id, vis, paper_text)
    refused += [{"field": a["field"], "reason": "the field was not asked for", "answer": a} for a in answers if a["field"] not in FIVE]
    out.update(answers=[a for a in answers if a["field"] in FIVE], refused=refused)
    if not state["id"]:
        return dict(out, status="not read", problems=["the reply does not carry the id of its request, so it was not used"])
    if state.get("before"):
        out["problems"].append("%d characters stood before the first line of the reply and were left out" % state["before"])
    if reply["finish"] == "length" or not state["done"]:
        return dict(out, status="read in part", problems=out["problems"] + ["the reply was cut off before its closing line"])
    if state["unreadable"]:
        return dict(out, status="read in part", problems=out["problems"] + ["%d lines of the reply could not be read" % state["unreadable"]])
    return out


# ------------------------------------------------------------------ the card with the papers, and the differences

def second_card(source, target, read_paper):
    """(card, evidence, rows for the differences) of one card of the second set. source is the folder of the README
    card, and the calls are stored in target. The answers of all papers on the card go through card.from_readme
    together. If one reply was not read in full, they fill nothing, as a README that was not read in full does.
    Raises card.Invalid if the README card or the card with the papers does not validate."""
    load = lambda *path: json.load(open(os.path.join(source, *path), encoding="utf-8"))
    made, evidence = load("card.json"), load("evidence.json")
    card.check(made, evidence["fields"])                     # first, so that no paper is read for a card that cannot be written
    papers = {"arxiv-%s.txt" % p["arxiv_id"]: p["url"] for p in evidence["fields"]["links.tech_report"].get("papers") or []}
    if not papers or (evidence["run"].get("reading") or {}).get("status") != "read":
        return made, evidence, []                            # no paper, or a README that was not read in full: its fields are not known to be empty
    record, answers, refused, calls = load("sources", "hub_record.json"), [], [], []
    for document in papers:
        text = open(os.path.join(source, "sources", document), "rb").read().decode("utf-8", "replace")
        reading = read_paper(record["id"], text, made["lineage"]["base_models"] or [], os.path.join(target, "calls", document[:-4]))
        calls.append(dict({"document": document}, **{k: reading[k] for k in ("status", "problems", "call") if k in reading}))
        place = lambda p: dict({k: v for k, v in p.items() if k != "section"}, document=document)       # headings are not found reliably in a PDF
        answers += [dict(a, passages=[place(p) for p in a["passages"]]) for a in reading["answers"]]
        refused += [dict(r, document=document) for r in reading["refused"]]
    unread = "; ".join("%s was not read in full (%s)" % (c["document"], c["status"]) for c in calls if c["status"] != "read") or None
    accounts = {card.letters(record["id"].split("/")[0]), card.letters(made["identity"]["developed_by"] or "")} - {""}
    # The record is given without metadata and without a name: neither is a statement of a paper, and both are on the README card.
    entries, refused = card.from_readme({"id": ""}, {"answers": answers, "refused": refused}, unread, accounts, "")
    refused = [dict(r, reason=r["reason"].replace("the README was not read in full", "a paper of this card was not read in full")
                                         .replace("README", "paper")) for r in refused]
    rows, fields = [], dict(evidence["fields"])
    for path in FIVE:
        (section, name), entry = path.split("."), entries[path]
        before, paper, stated = made[section][name], entry["value"], entry.get("passages") or []
        for p in stated + entry.get("about_a_base_model", []):
            p["url"] = papers[p["document"]]                 # the address of the paper, which has no lines to link to
        if not stated:
            continue                                         # the papers state nothing for the model or its series
        if paper is None:
            outcome, paper = SEVERAL, [json.loads(v) for v in sorted({json.dumps(p["value"], sort_keys=True) for p in stated})]
        elif before is None:
            outcome, made[section][name] = FILLED, paper
            fields[path] = dict({k: v for k, v in entry.items() if k != "value"}, document=stated[0]["document"], url=stated[0]["url"],
                                on_the_readme_card=fields[path])
        else:
            outcome = SAME if (sorted(before) == sorted(paper) if isinstance(paper, list) else before == paper) else OTHER
        rows.append({"model": made["identity"]["model_id"], "field": path, "readme": before, "paper": paper, "outcome": outcome, "passages": stated})
    card.check(made, fields)
    return made, dict(evidence, fields=fields, run=dict(evidence["run"], second_source={"papers": calls, "refused": refused})), rows


def cell(value, several=False):
    """A value as differences.md shows it."""
    if isinstance(value, list):
        return (" and " if several else ", ").join(cell(v) for v in value)
    if isinstance(value, dict):
        return "%s %s" % (format(value["value"], ","), value["unit"])
    return "empty" if value is None else str(value)


def page(result):
    """differences.md: the count of every outcome, then one row per card and field for which a paper states
    something for the model or its series."""
    rows = result["rows"]
    lines = ["# What the papers state, next to the cards built from the READMEs", "",
             "%d cards, %d of them with a paper on the card. The README leads: a value of the README card is never changed, and a field "
             "that is empty there is filled if the papers state it for the model or its series." % (len(result["cards"]), result["with_a_paper"]),
             "", "| Outcome | Rows |", "|---|---|"] + ["| %s | %d |" % (o, sum(r["outcome"] == o for r in rows)) for o in OUTCOMES]
    where = lambda p: "%s, line %d: %s" % (p["document"], p["line_from"], " ".join(p["quote"].split()).replace("|", "/")[:160])
    lines += ["", "| Model | Field | README card | The paper states | Outcome | Where the paper says it |", "|---|---|---|---|---|---|"]
    lines += ["| %s | %s | %s | %s | %s | %s |" % (r["model"], r["field"].split(".")[1], cell(r["readme"]), cell(r["paper"], r["outcome"] == SEVERAL),
                                                   r["outcome"], where(r["passages"][0])) for r in rows]
    lines += ["", "Papers that were not read in full, so that no paper fills a field of their card: %s." % ("; ".join(result["not_read_in_full"]) or "none"),
              "", "Cards that did not validate and were not written: %s." % ("; ".join("%s (%s)" % item for item in result["not_written"].items()) or "none")]
    return "\n".join(lines) + "\n"


def build(cards_dir, out_dir, read_paper=read_paper):
    """Write the second set of cards into out_dir, which has to be a new folder, and differences.json and differences.md
    next to the cards. Returns what differences.json holds. A card without a paper is copied unchanged. Every card
    is validated (card.check) before it is written. A card that fails is not written and is listed by its folder.
    If the spending limit of the reading model is reached, llm.SpendingLimit ends the build before the differences."""
    names = sorted(name for name in os.listdir(cards_dir) if os.path.exists(os.path.join(cards_dir, name, "card.json")))
    os.makedirs(out_dir)                                     # fails if the folder is there, so that nothing is ever overwritten
    result = {"cards": [], "with_a_paper": 0, "not_read_in_full": [], "not_written": {}, "rows": []}
    for name in names:
        source, target = os.path.join(cards_dir, name), os.path.join(out_dir, name)
        try:
            made, evidence, rows = second_card(source, target, read_paper)
        except card.Invalid as e:
            result["not_written"][name] = str(e)
            continue
        papers = evidence["run"].get("second_source", {}).get("papers", [])
        shutil.copytree(source, target, dirs_exist_ok=True)   # the calls for its papers are stored in the folder already
        for file, data in (("card.json", made), ("evidence.json", evidence)) if papers else ():
            with open(os.path.join(target, file), "w", encoding="utf-8") as f:
                json.dump(data, f, indent=1, ensure_ascii=False)
        result["cards"].append(name)
        result["with_a_paper"] += bool(papers)
        result["not_read_in_full"] += ["%s, %s (%s)" % (name, p["document"], "; ".join(p["problems"]) or p["status"])
                                       for p in papers if p["status"] != "read"]
        result["rows"] += rows
    for file, text in (("differences.json", json.dumps(result, indent=1, ensure_ascii=False)), ("differences.md", page(result))):
        with open(os.path.join(out_dir, file), "w", encoding="utf-8") as f:
            f.write(text)
    return result
