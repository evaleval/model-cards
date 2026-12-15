"""Assemble the card of one model, say where every value comes from, and validate it.

card.json has exactly the fields of the schema (version 2.1), with null for an empty field. evidence.json says for
every field how it was filled or why it is empty, and lists the answers that failed a check, every
document with its status, and the run. A card is put together in the folder of the run and moved to its
place only when it validates, so the output folder never holds a card that is half written or invalid.
"""
import json
import os
import re
import shutil

import jsonschema

from . import facts, paper, sources
from . import read as reader
from .facts import empty
from .read import CODE, CUTOFF, LANGS, READ, RISKS, SIZE, STEPS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = json.load(open(os.path.join(ROOT, "schema", "model-card-v2.1.schema.json")))
# The section risks is no part of the schema file since 14 December 2026 (it is off the cards since 1 December).
# Its block is kept here for the tests written before 3 December, which also read the quotations: with
# read.QUOTATIONS switched on a card carries the section and is checked against the schema with this block in it.
RISKS_BLOCK = {
    "title": "Risks and Qualifications", "type": "object", "additionalProperties": False,
    "required": ["documented_qualifications"],
    "properties": {"documented_qualifications": {
        "description": "Source quotations about limitations, usage conditions, and safeguards, each labelled with its category.",
        "type": ["array", "null"], "minItems": 1, "uniqueItems": True,
        "items": {"type": "object", "additionalProperties": False, "required": ["category", "quotation", "heading"],
                  "properties": {"category": {"enum": ["limitation", "usage-condition", "safeguard"]},
                                 "quotation": {"type": "string", "minLength": 1},
                                 "heading": {"description": "The nearest heading above the quotation in the source, or null if it stands under none.",
                                             "type": ["string", "null"], "minLength": 1}}}}},
}


def with_risks(schema):
    """The schema with the section risks as an optional section before the record fields, where it stood."""
    properties = {name: block for name, block in schema["properties"].items() if name != "record"}
    properties.update(risks=RISKS_BLOCK, record=schema["properties"]["record"])
    return dict(schema, properties=properties)


def fields_of(schema):
    return ["%s.%s" % (section, name) for section, block in schema["properties"].items() for name in block["properties"]]


SCHEMA_WITH_RISKS = with_risks(SCHEMA)
FIELDS, FIELDS_WITH_RISKS = fields_of(SCHEMA), fields_of(SCHEMA_WITH_RISKS)
LANGUAGES = set(SCHEMA["properties"]["specifications"]["properties"]["languages"]["items"]["enum"])
ADAPTATIONS = SCHEMA["properties"]["training_context"]["properties"]["adaptations"]["items"]["enum"]
GITHUB = re.compile(r"https?://github\.com/([^/\s]+)/([^/\s]+)$")
NAMED_INSTRUCT = re.compile(r"instruct|chat", re.I)                   # in the name of a repository: Phi-3-mini-128k-instruct, Yi-6B-Chat


class Invalid(RuntimeError):
    """The card does not validate against the schema. It is not put into the output folder."""


def letters(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def card_fields():
    """The fields of a card: those of the schema. The section risks is on a card only if the quotations are read
    (read.QUOTATIONS), which no run does."""
    return list(FIELDS_WITH_RISKS if reader.QUOTATIONS else FIELDS)


def schema_in_use():
    return SCHEMA_WITH_RISKS if reader.QUOTATIONS else SCHEMA


def own_account(account, accounts):
    """Whether a GitHub account is the developers': its letters and digits are a name of theirs, or begin with one
    (QwenLM for Qwen). A name of fewer than three characters has to be the whole account."""
    name = letters(account)
    return any(name == known or (len(known) >= 3 and name.startswith(known)) for known in accounts)



def from_readme(record, reading, why_unread, accounts, blob):
    """The six fields with a part that is read from the README. Returns ({field: entry}, answers that failed a check).
    why_unread says why there is no complete reading, and is None if there is one. An answer about the model or
    about its own series fills a field. An answer about a base model never does. It is kept in the entry of its
    field with that label. accounts are the developers' names, in letters and digits."""
    use, base = {path: [] for path in READ}, {path: [] for path in READ}
    refused = list((reading or {}).get("refused", []))

    def refuse(answer, reason):
        refused.append({"field": answer["field"], "reason": reason, "answer": answer})

    for a in (reading or {}).get("answers", []):
        github = GITHUB.match(str(a["value"])) if a["field"] == CODE else None
        if why_unread:
            refuse(a, "not used, because the README was not read in full")
        elif a["about"] == "base":
            base[a["field"]].append(a)
        elif a["field"] == CODE and (not github or not own_account(github.group(1), accounts)):
            refuse(a, "not a repository under a GitHub account with the developers' name")
        elif a["field"] == CODE and "cookbook" in github.group(2).lower():
            refuse(a, "a cookbook, which is no code of the model")
        elif a["field"] == LANGS and [code for code in a["value"] if code not in LANGUAGES]:
            refuse(a, "names a value that is no code of ISO 639")
        else:
            use[a["field"]].append(a)

    def places(answers):
        return [dict(p, about=a["about"], value=a["value"], url="%s?code=true#L%d-L%d" % (blob, p["line_from"], p["line_to"]))
                for a in answers for p in a["passages"]]

    def read(path, value, nothing):
        return {"value": value, "filled_by": "read", "document": "README.md", "passages": places(use[path])} if value else empty(nothing)

    def one(path, nothing):
        values = sorted({json.dumps(a["value"], sort_keys=True) for a in use[path]})
        if len(values) > 1:
            return empty("the README states several values for this model, and no rule picks one (%s)" % ", ".join(values),
                         passages=places(use[path]))
        return read(path, use[path][0]["value"] if values else None, nothing)

    meta, left_out = facts.metadata_languages(record, LANGUAGES)
    notes = {k: v for k, v in (("metadata_codes", meta), ("metadata_values_that_are_no_code", left_out)) if v}
    if why_unread:
        return {path: empty(why_unread, **(notes if path == LANGS else {})) for path in READ}, refused
    codes = list(dict.fromkeys(meta + [code for a in use[LANGS] for code in a["value"]]))
    languages = read(LANGS, codes, "neither the metadata nor the text of the README names a language for this model")
    if meta and use[LANGS]:
        languages = facts.filled(codes, "cardData.language", by="copied and read", passages=places(use[LANGS]))
    elif meta:
        languages = facts.filled(codes, "cardData.language")
    quotations = {}                                # a sentence that stands twice is listed once, under its first heading
    for a in use[RISKS]:
        for p in a["passages"]:
            quotations.setdefault((a["value"], p["quotation"]), p.get("heading"))
    steps = list(dict.fromkeys(step for a in use[STEPS] for step in a["value"]))
    named = NAMED_INSTRUCT.search(record["id"].rsplit("/", 1)[-1])                     # such a name counts (since 3 December 2026)
    by_name = bool(named) and "instruction-tuned" not in steps
    steps += ["instruction-tuned"] if by_name else []
    steps.sort(key=lambda step: (ADAPTATIONS + [step]).index(step))                    # a step off the list stays, and the schema refuses it
    adaptations = read(STEPS, steps, "the README states none of the four adaptation steps for this model")
    if by_name:
        note = {"from_the_name": "the name of the repository holds %r, which counts as instruction-tuned" % named.group(0)}
        adaptations = (dict(adaptations, filled_by="copied and read", **note) if use[STEPS]
                       else facts.filled(steps, "id (the name of the repository)", **note))
    entries = {
        LANGS: dict(languages, **notes),
        SIZE: one(SIZE, "the README states no amount of training data for this model"),
        CUTOFF: one(CUTOFF, "the README states no cutoff for this model"),
        STEPS: adaptations,
        CODE: read(CODE, list(dict.fromkeys(a["value"] for a in use[CODE])),
                   "the README gives no GitHub repository of the developers as the code for this model"),
        RISKS: read(RISKS, [{"category": category, "quotation": words, "heading": title} for (category, words), title in quotations.items()],
                    "the README states no limitation, usage condition or safeguard for this model"),
    }
    for path, entry in entries.items():
        failed = len([r for r in refused if r["field"] == path])
        if base[path]:
            entry["about_a_base_model"] = places(base[path])
        if entry["value"] is None and base[path]:
            entry["reason"] += ". What it states about a base model does not count"
        if entry["value"] is None and failed:
            entry["reason"] += ". %d %s of the reading model failed a check (see refused)" % (failed, "answer" if failed == 1 else "answers")
    return entries, refused


def template_cutoff(run, record, bases, unlisted, files, documents):
    """The cutoff of the chat template (facts.template_cutoff). If the template names one, the record of each base
    model that Hugging Face lists is fetched, to see whose line it is. A base model that is set aside is not
    fetched and counts as not compared."""
    base_lines, unchecked = {}, list(unlisted)
    for base in bases if facts.cutoff_lines(record) else []:
        name = "base_model__%s.json" % base["id"].replace("/", "__")
        try:
            base_record, got = sources.hub_record(run, base["id"])
        except sources.SetAside:
            documents.append({"name": name, "url": "%s/api/models/%s" % (sources.HUB, base["id"]), "status": sources.NOT_FETCHED})
            unchecked.append(base["id"])
            continue
        if base_record is not None and run.is_set_aside(base_record.get("id")):       # reached under an old name of the repository
            documents.append(dict(sources.document(name, got), status=sources.FETCHED_BY_MISTAKE))
            unchecked.append(base["id"])
            continue
        documents.append(sources.document(name, got))
        if base_record is None:
            unchecked.append(base["id"])
        else:
            base_lines[base["id"]], files[name] = facts.cutoff_lines(base_record), got["data"]
    return facts.template_cutoff(record, base_lines, unchecked)


def check(card, fields):
    """Raises Invalid if the card breaks the schema or a field has neither a source nor a reason."""
    errors = sorted(jsonschema.Draft202012Validator(schema_in_use()).iter_errors(card), key=lambda e: [str(p) for p in e.absolute_path])
    problems = ["%s: %s" % (".".join(str(p) for p in e.absolute_path) or "card", e.message[:300]) for e in errors]
    for path in fields:
        value, entry = card[path.split(".")[0]][path.split(".")[1]], fields[path]
        if (value is None) != bool(entry.get("reason")) or (value is not None and not entry.get("filled_by")):
            problems.append("%s: the evidence does not say how the field was filled or why it is empty" % path)
    if problems:
        raise Invalid("the card does not validate. " + "; ".join(problems))


def build(repo_id, out_root, run, registry, read=True, text_of=None, read_readme=reader.read_readme):
    """Build the card of one model and write its folder. Returns {'model_id', 'folder', 'incomplete'}, where
    incomplete says what the next run has to try again: the README was not read in full although the run asked
    for it, or a paper that it names could not be fetched. Raises sources.NoRecord, web.FetchError or Invalid,
    and then the output folder gets no card. text_of gives the text of a paper (paper.text if it is not given).
    The README is read once."""
    src = sources.collect(run, repo_id)
    record, files, documents = src["record"], src["files"], src["documents"]
    entries = facts.copied(src, registry, repo_id)
    model_id = entries["identity.model_id"]["value"]
    bases = entries["lineage.base_models"]["value"] or []
    work = os.path.join(run.folder, model_id.replace("/", "__"))
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(os.path.join(work, "calls"))

    readme = next(d for d in documents if d["name"] == "README.md")
    reading, why_unread = None, None
    if src["readme"] is None:
        why_unread = "README.md " + readme["status"]
    elif not read:
        why_unread = "not read in this run"
    else:
        reading = read_readme(record["id"], src["readme"], bases, os.path.join(work, "calls"))
        if reading["status"] != "read":
            why_unread = "the README was not read in full (%s): %s" % (reading["status"], "; ".join(reading["problems"]) or "no reason given")
    if src["readme"] is not None:
        readme["status"] += ", " + (reading["status"] if reading else why_unread)
    accounts = {letters(record["id"].split("/")[0]), letters(entries["identity.developed_by"]["value"] or "")} - {""}
    blob = "%s/%s/blob/%s/README.md" % (sources.HUB, record["id"], record.get("sha"))
    read_entries, refused = from_readme(record, reading, why_unread, accounts, blob)
    entries.update(read_entries)

    if entries[CUTOFF]["value"] is None:
        # The chat template counts only if the README is known to state no cutoff: it was read in full and
        # no answer, used or refused, speaks of one. Or there is no README.
        template = template_cutoff(run, record, bases, entries["lineage.base_models"].get("declared_but_not_listed", []), files, documents)
        spoken_of = [x for x in (reading or {}).get("answers", []) + refused if x["field"] == CUTOFF]
        if src["readme"] is not None and why_unread:
            entries[CUTOFF] = empty(why_unread, chat_template=template)
        elif spoken_of:
            entries[CUTOFF] = dict(entries[CUTOFF], chat_template=template,
                                   reason=entries[CUTOFF]["reason"] + ". The README speaks of a cutoff, so the chat template does not count")
        elif template["value"]:
            entries[CUTOFF] = dict(template, note=why_unread or entries[CUTOFF]["reason"])
        else:
            entries[CUTOFF] = empty("%s, and %s" % (why_unread or entries[CUTOFF]["reason"], template["reason"]))
    if src["readme"] is None:
        entries["links.tech_report"], papers, texts = empty(why_unread), [], {}
    else:
        entries["links.tech_report"], papers, texts = paper.tech_report(src["readme"], record["id"], text_of or paper.text)
    unfetched = ["%s (%s)" % (d["url"], d["status"].split(": ", 1)[-1]) for d in papers if d["status"].startswith("could not be fetched")]
    incomplete = [why_unread] if reading and why_unread else []
    if unfetched:                                # the card is written as the rule gives it, and the next run tries again
        incomplete.append("not every paper that the README names could be fetched: " + ", ".join(unfetched))
    files.update({name: text.encode() for name, text in texts.items()})
    files["registry_manifest.json"] = registry["manifest"]
    documents += papers + registry["documents"]

    card, on_the_card = {}, card_fields()
    for path in on_the_card:
        card.setdefault(path.split(".")[0], {})[path.split(".")[1]] = entries[path]["value"]
    address = {d["name"]: d["url"] for d in documents}
    fields = {path: {k: v for k, v in entries[path].items() if k != "value"} for path in on_the_card}
    for entry in fields.values():
        if entry.get("document") in address:
            entry["url"] = address[entry["document"]]
    evidence = {"model_id": model_id, "requested_as": repo_id, "revision": record.get("sha"),
                "run": {"id": run.id, "read": bool(read),
                        "reading": reading and {k: reading[k] for k in ("status", "problems", "call") if k in reading}},
                "documents": [dict(d, in_sources=d["name"] in files) for d in documents], "fields": fields, "refused": refused}
    for name, data in files.items():
        path = os.path.join(work, "sources", name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    for name, data in (("card.json", card), ("evidence.json", evidence)):
        with open(os.path.join(work, name), "w") as f:
            json.dump(data, f, indent=1, ensure_ascii=False)
    check(card, fields)                          # a card that fails stays in the folder of the run
    final = os.path.join(out_root, model_id.replace("/", "__"))
    shutil.rmtree(final, ignore_errors=True)
    os.replace(work, final)
    return {"model_id": model_id, "folder": final, "incomplete": "; ".join(incomplete) or None}
