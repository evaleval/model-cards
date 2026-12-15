"""The copied fields: values that code takes from the Hub record, config.json and EvalEval's registry.

Every function returns one entry. A filled entry is {'value', 'filled_by', 'document', 'key'}, an empty
one is {'value': None, 'filled_by': None, 'reason'}. A value is bare and typed. Nothing is put right
here: a value the schema does not allow makes the card fail (card.py).
"""
import re

RECORD, CONFIG, TABLE = "hub_record.json", "config.json", "registry_canonical_models.parquet"
OTHER_CONTEXT_KEYS = ("n_positions", "n_ctx", "max_seq_len", "max_sequence_length")
WEIGHT_FORMATS = (".safetensors", ".gguf", ".onnx", ".ckpt", ".h5", ".msgpack", ".tflite")
STATE_FORMATS = (".bin", ".pt", ".pth")        # these also hold training state, so the file name has to say model
MONTHS = ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december")
CUTOFF = re.compile(r"(?:knowledge\s+cut-?\s?off(?:\s+date)?|cutting\s+knowledge\s+date)\s*:?\s*"
                    r"(\d{4}-\d{2}(?:-\d{2})?|[A-Za-z]{3,9}\.?\s+(?:\d{1,2},?\s+)?\d{4})", re.I)
TYPES = ("text", "image", "audio", "video")    # the order in which input and output types stand on a card
# What a task of Hugging Face says about input and output. any-to-any says nothing definite, and the output of
# feature-extraction is a vector, for which the list of types has no word.
TASK_IO = {
    "text-generation": (["text"], ["text"]),
    "image-text-to-text": (["image", "text"], ["text"]),
    "audio-text-to-text": (["audio", "text"], ["text"]),
    "video-text-to-text": (["text", "video"], ["text"]),
    "automatic-speech-recognition": (["audio"], ["text"]),
    "automatic-speech-translation": (["audio"], ["text"]),
    "text-to-image": (["text"], ["image"]),
    "feature-extraction": (["text"], None),
    "any-to-any": (None, None),
}
# A switch for reasoning is a variable that the chat template evaluates (string literals are emptied first, so that
# a word in a default system prompt does not count), or a soft switch that the template looks for in the user's
# text. A field of a message (message.thinking, message['reasoning']) is no switch. A mark is a tag with which the
# template lays out reasoning. </think> is no soft switch /think.
JINJA = re.compile(r"\{%-?(.*?)-?%\}|\{\{-?(.*?)-?\}\}", re.S)
LITERAL = re.compile(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"", re.S)
SWITCH_VARIABLE = re.compile(r"(?<![.\w\[])(enable_thinking|thinking_mode|thinking_budget|reasoning_effort|enable_reasoning|thinking|reasoning)\b(?!\s*=[^=])")
SOFT_SWITCH = re.compile(r"/no_think|(?<![<\w])/think\b|detailed thinking")
MARKS = re.compile(r"</?think>|reasoning_content|<\|channel\|>|\[THINK\]")
TOOLS_VARIABLE = re.compile(r"(?<![.\w\[])tools\b")
TOOLS_FIELD = re.compile(r"\[\s*['\"]tools['\"]\s*\]")
EXPERTS = re.compile(r"(?:^|\.)(?:num_(?:local_)?experts|n_routed_experts|num_routed_experts|num_experts_per_tok|moe_num_experts|n_experts)$")
LICENSE_NAME = re.compile(r"[a-z0-9][a-z0-9._+-]*")


def filled(value, key, document=RECORD, by="copied", **notes):
    return dict({"value": value, "filled_by": by, "document": document, "key": key}, **notes)


def empty(reason, **notes):
    return dict({"value": None, "filled_by": None, "reason": reason}, **notes)


def as_list(value):
    return value if isinstance(value, list) else [] if value in (None, "") else [value]


def date_of(words):
    """A date in the form of the card, which is year and month: '2024-04' for 'April 2024', and '2025-05' for
    'May 1, 2025'. The day is left out, and it stays in the words of the passage. None if
    the words are no date."""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", words.strip())
    if m:
        year, month, day = m.group(1), int(m.group(2)), m.group(3)
    else:
        m = re.fullmatch(r"([A-Za-z]{3,9})\.?\s+(?:(\d{1,2}),?\s+)?(\d{4})", words.strip())
        named = [k for k, name in enumerate(MONTHS, 1) if m and name.startswith(m.group(1).lower())]
        if len(named) != 1:
            return None
        year, month, day = m.group(3), named[0], m.group(2)
    if not 1 <= month <= 12 or (day and not 1 <= int(day) <= 31):
        return None
    return "%s-%02d" % (year, month)


def base_models(record):
    """The base models as Hugging Face resolves them: its tags base_model:<relationship>:<id>."""
    typed = [tag.split(":", 2) for tag in record.get("tags") or [] if tag.startswith("base_model:") and tag.count(":") >= 2]
    return [{"id": base, "relationship": relationship} for _, relationship, base in typed]


def config_templates(record):
    """The chat templates among the configuration files of the repository, as the Hub record gives them."""
    config = record.get("config") or {}
    texts = []
    for given in ((config.get("tokenizer_config") or {}).get("chat_template"), config.get("chat_template_jinja")):
        named = given if isinstance(given, list) else [{"template": given}]        # one template, or several with names
        texts += [t.get("template") for t in named if isinstance(t, dict)]
    return [t for t in texts if isinstance(t, str) and t]


def gguf_template(record):
    """The chat template that a GGUF file of the repository holds, as the Hub record gives it. Such a repository has
    no tokenizer configuration, so until 14 December 2026 its card said that it ships no chat template."""
    gguf = record.get("gguf")
    template = gguf.get("chat_template") if isinstance(gguf, dict) else None
    return [template] if isinstance(template, str) and template else []


def templates(record):
    """The chat templates the repository ships: those of its configuration files, and the one of its GGUF file."""
    return list(dict.fromkeys(config_templates(record) + gguf_template(record)))


def template_key(record):
    """Where the Hub record holds the chat template, for the evidence."""
    return "gguf.chat_template" if gguf_template(record) and not config_templates(record) else "config (chat template)"


PLACEHOLDER_CREATED = "2022-03-02T23:29:"      # Hugging Face began to store creation dates at this minute and gives it for
                                               # every repository made before (seen as 23:29:04 and 23:29:05)


def release_date(record):
    """The day the repository was created. Empty where the Hub record only holds its placeholder (14 December 2026)."""
    created = record.get("createdAt") or ""
    if not created:
        return empty("the Hub record has no creation date")
    if created.startswith(PLACEHOLDER_CREATED):
        return empty("the Hub record gives %s as the creation date, which is the placeholder of Hugging Face for every "
                     "repository made before it stored creation dates" % created, key="createdAt")
    return filled(created[:10], "createdAt")


def cutoff_lines(record):
    """{cutoff statement of a chat template, in lower case with single spaces: its date in the form of the card}"""
    found = {}
    for template in templates(record):
        for m in CUTOFF.finditer(template):
            if date_of(m.group(1)):
                found[" ".join(m.group(0).lower().split())] = date_of(m.group(1))
    return found


def template_cutoff(record, base_lines, unchecked):
    """The cutoff that the model's chat template states as its own. base_lines is {base model: cutoff_lines of
    its record}. unchecked lists the base models whose chat template could not be looked at."""
    lines = cutoff_lines(record)
    if not lines:
        return empty("the chat template names no cutoff" if templates(record) else "the repository ships no chat template")
    if len(set(lines.values())) > 1:
        return empty("the chat template names several cutoffs (%s)" % ", ".join(sorted(set(lines.values()))))
    line, date = sorted(lines.items())[0]
    same = sorted(base for base, theirs in base_lines.items() if set(lines) & set(theirs))
    if same:
        return empty("the chat template of the base model %s has the same cutoff line, so the line is not this model's own" % ", ".join(same),
                     line=line)
    if unchecked:
        return empty("the chat template names a cutoff, but it could not be compared with the base model %s" % ", ".join(unchecked), line=line)
    return filled(date, template_key(record), line=line, compared_with=sorted(base_lines))


def metadata_languages(record, codes):
    """(codes of ISO 639 in the language entry of the README metadata, the values that are none)."""
    values = [str(v).strip().lower() for v in as_list((record.get("cardData") or {}).get("language"))]
    return list(dict.fromkeys(v for v in values if v in codes)), [v for v in values if v not in codes]


def is_weight_file(name):
    base = name.lower().rsplit("/", 1)[-1]
    return base.endswith(WEIGHT_FORMATS) or (base.endswith(STATE_FORMATS) and "model" in base)


def context_length(config, why_missing):
    if config is None:
        return empty(why_missing)
    places = [("max_position_embeddings", config), ("text_config.max_position_embeddings", config.get("text_config"))]
    for key, block in places + [(k, config) for k in OTHER_CONTEXT_KEYS]:
        value = block.get(key.split(".")[-1]) if isinstance(block, dict) else None
        if isinstance(value, int) and not isinstance(value, bool) and value > 0:
            return filled(value, key, CONFIG)
    return empty("config.json has no context key")


def weights(record):
    """(num_parameters, precision) from the counts of stored tensors by data type. Both are empty when an integer
    data type holds more than a tenth of the stored elements: the weights are then packed, so the total is no
    parameter count and the stored data types are not the precision of the weights."""
    counts = (record.get("safetensors") or {}).get("parameters") or {}
    total, stored = (record.get("safetensors") or {}).get("total"), sum(counts.values())
    if not total or not stored:
        none = empty("the Hub record has no counts of the stored tensors")
        return none, none
    largest_first = sorted(counts, key=lambda dtype: (-counts[dtype], dtype))
    packed = sum(n for dtype, n in counts.items() if dtype[0] in "IU") / stored
    if packed <= 0.1:
        return (filled(total, "safetensors.total"),
                filled([dtype for dtype in largest_first if counts[dtype] >= stored / 100], "safetensors.parameters"))
    why = "an integer data type holds %.0f%% of the stored elements, so the weights are packed and " % (100 * packed)
    return (empty(why + "the total (%d) is no parameter count" % total),
            empty(why + "the stored data types (%s) are not the precision of the weights" % ", ".join(largest_first)))


def flat(o, prefix=""):
    """(key path, value) of every entry of a nested dict."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield prefix + k, v
            if isinstance(v, dict):
                yield from flat(v, prefix + k + ".")


def license_of(card):
    """The declared license id. Where that is other, the name the developers give the license next to it, in
    lowercase with hyphens."""
    declared, name = card.get("license"), card.get("license_name")
    if declared == "other" and isinstance(name, str) and name.strip():
        spelled = re.sub(r"[\s_]+", "-", name.strip().lower())
        if LICENSE_NAME.fullmatch(spelled):
            return filled(spelled, "cardData.license_name", declared_as="other")
        return filled("other", "cardData.license", note="the license name %r has no form the card can hold" % name)
    if declared in (None, "", []):
        return empty("the metadata of the README declares no license")
    return filled(declared, "cardData.license")


def architecture(record, config, why_missing):
    """(architecture_type, architecture_family). The type is mixture-of-experts if the configuration counts experts,
    and dense if config.json is there and counts none. Without config.json it cannot be said that a model has no
    experts. The family is the model type of the configuration, from the Hub record or else from config.json."""
    of_record = record.get("config") or {}
    experts = {k: v for source in (config or {}, of_record) for k, v in flat(source)
               if EXPERTS.search(k) and isinstance(v, (int, float)) and not isinstance(v, bool) and v > 1}
    if experts:
        kind = filled("mixture-of-experts", "expert counts of the configuration", CONFIG if config is not None else RECORD, expert_keys=experts)
    elif config is not None:
        kind = filled("dense", "no expert count in the configuration", CONFIG)
    else:
        kind = empty("%s, so it cannot be said whether the model has experts" % why_missing)
    if of_record.get("model_type"):
        family = filled(of_record["model_type"], "config.model_type")
    elif isinstance((config or {}).get("model_type"), str) and config["model_type"]:
        family = filled(config["model_type"], "model_type", CONFIG)
    else:
        family = empty("neither the Hub record nor config.json has a model type of the configuration")
    return kind, family


def input_output(record, config):
    """(input_modalities, output_modalities). Input types come from the task, from further task names among the
    tags and from a vision or audio part of config.json. Where one of these shows an input besides text, the content
    types that the chat template handles count too.
    The output is what the task says, or text for a class of model that generates text."""
    task, tags, template = record.get("pipeline_tag"), record.get("tags") or [], "\n".join(templates(record))
    classes = [str(c) for c in (record.get("config") or {}).get("architectures") or []]
    generates_text = any(c.endswith(("ForCausalLM", "ForConditionalGeneration")) for c in classes)
    by_task_in, by_task_out = TASK_IO.get(task, (None, None))
    found = {}

    def add(kinds, where):
        for kind in kinds:
            found.setdefault(kind, []).append(where)

    add(by_task_in or [], "task %s" % task)
    for tag in tags:
        if tag != task and tag in TASK_IO and TASK_IO[tag][0]:
            add(TASK_IO[tag][0], "tag %s" % tag)
    add([m for m, key in (("image", "vision_config"), ("audio", "audio_config")) if isinstance((config or {}).get(key), dict)], "config.json")
    if set(found) - {"text"}:                     # a chat template alone is no sign: a text model can ship the template of its series
        add([m for m in ("image", "video", "audio") if re.search(r"['\"]%s(?:_url)?['\"]|<\|?%s" % (m, m), template)], "chat template")
    if "text" not in found and (generates_text or (found and template)):
        add(["text"], "class of the model" if generates_text else "chat template")
    takes = [kind for kind in TYPES if kind in found]
    gives = by_task_out or (["text"] if generates_text and task != "feature-extraction" else None)
    into = (filled(takes, "pipeline_tag, tags, chat template, config.json", found_in=found) if takes
            else empty("neither the task, the tags, the chat template nor the configuration says what the model takes in"))
    if gives:
        out = filled([kind for kind in TYPES if kind in gives], "pipeline_tag" if by_task_out else "config.architectures")
    elif task == "feature-extraction":
        out = empty("the task is feature-extraction, whose output is a vector, and the list of types has no word for it")
    else:
        out = empty("the task names no output, and the class of the model does not say that it generates text")
    return into, out


def chat_template_fields(record):
    """(reasoning_mode, tool_use), read from the chat template: what the model is set up for. Reasoning is true if
    the template has a switch for it or lays reasoning out with a mark. Tool use is true if the template takes
    tool definitions, as a variable or as a field of a message. Without a chat template both are empty."""
    template = "\n".join(templates(record))
    if not template:
        return empty("the repository ships no chat template"), empty("the repository ships no chat template")
    evaluated = " \n ".join(LITERAL.sub("''", a or b) for a, b in JINJA.findall(template))
    switch = sorted(set(SWITCH_VARIABLE.findall(evaluated)) | set(SOFT_SWITCH.findall(template)))
    marks = sorted(set(MARKS.findall(template)))
    variable, field = bool(TOOLS_VARIABLE.search(evaluated)), bool(TOOLS_FIELD.search(template))
    key = template_key(record)
    return (filled(bool(switch or marks), key, switch=switch, marks=marks),
            filled(variable or field, key, tools_as_a_variable=variable, tools_as_a_field_of_a_message=field))


def copied(src, registry, requested):
    """{field path: entry} for every field that is copied or looked up. `requested` is the id the card was asked for."""
    record, config_status = src["record"], next(d["status"] for d in src["documents"] if d["name"] == CONFIG)
    card, tags = record.get("cardData") or {}, record.get("tags") or []
    row = registry["models"].get(requested) or registry["models"].get(record["id"])
    renamed = {} if record["id"] == (row or record)["id"] else {"note": "Hugging Face answers under the name %s" % record["id"]}
    bases = base_models(record)
    unlisted = [str(b) for b in as_list(card.get("base_model")) if str(b) not in [x["id"] for x in bases]]
    files = [s.get("rfilename") or "" for s in record.get("siblings") or []]
    weight_files = [name for name in files if is_weight_file(name)]

    def take(value, key, reason, **notes):
        return filled(value, key, **notes) if value not in (None, "", []) else empty(reason, **notes)

    f = {
        "identity.model_id": filled(row["id"], "id", TABLE, "looked up", **renamed) if row
        else filled(record["id"], "id", note="EvalEval's registry has no row for this repository"),
        "identity.revision": filled(record.get("sha"), "sha"),
        "identity.developed_by": filled(row["org_id"], "org_id", TABLE, "looked up") if row and row["org_id"]
        else empty("EvalEval's registry has no %s for this repository" % ("organization" if row else "row")),
        "identity.model_type": take(record.get("pipeline_tag"), "pipeline_tag", "the Hub record has no task type"),
        "identity.license": license_of(card),
        "identity.release_date": release_date(record),
        "lineage.base_models": take(bases, "tags (base_model:<relationship>:<id>)", "Hugging Face lists no base model",
                                    **({"declared_but_not_listed": unlisted} if unlisted else {})),
        "lineage.successors": take([str(x) for x in as_list(card.get("new_version"))], "cardData.new_version",
                                   "the metadata of the README names no successor"),
        "specifications.library": take(record.get("library_name"), "library_name", "Hugging Face shows no library for the repository"),
        "specifications.context_length": context_length(src["config"], "config.json " + config_status),
        "specifications.custom_code": filled("custom_code" in tags, "tags"),
        "specifications.conversational": filled(bool(templates(record)), template_key(record)),
        "training_context.training_data": take(as_list(card.get("datasets")), "cardData.datasets", "the metadata of the README declares no dataset"),
        "access_and_adoption.gated": empty("the Hub record has no approval setting") if record.get("gated") is None
        else filled("none" if record["gated"] is False else record["gated"], "gated"),     # none, auto or manual (14 December 2026)
    }
    f["specifications.architecture_type"], f["specifications.architecture_family"] = architecture(record, src["config"], "config.json " + config_status)
    f["specifications.input_modalities"], f["specifications.output_modalities"] = input_output(record, src["config"])
    f["specifications.reasoning_mode"], f["specifications.tool_use"] = chat_template_fields(record)
    f["specifications.num_parameters"], f["specifications.precision"] = weights(record)
    f["access_and_adoption.access_type"] = (
        filled("open_weights", "siblings", weight_files=len(weight_files), first=weight_files[0]) if weight_files
        else filled("unknown", "siblings", note="no weight file among the %d files of the repository" % len(files)))
    # open_weights, closed_weights and unknown are the words of Every Eval Ever (model_availability in its schema, read
    # again on 14 December 2026), so they keep its spelling and are not written like the card's own lists.
    f["record.schema_version"] = {"value": "2.1", "filled_by": "set by the pipeline"}
    f["record.retrieved_timestamp"] = filled(src["retrieved"], "time the Hub record was fetched")
    f["record.registry_revision"] = filled(registry["revision"], "seed_git_sha, first 8 characters", "registry_manifest.json")
    return f
