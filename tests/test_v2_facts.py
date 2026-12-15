"""The copied fields, on the stored records of the sample and of the 15 old cards."""
import json
from collections import Counter

import pytest

from conftest import GRANITE, SAMPLE_IDS, StoredRun, record_of, stored_file
from modelcards import facts, sources
from modelcards.card import LANGUAGES

FETCHED = [i for i in SAMPLE_IDS if stored_file(i, "hub_record.json")]


@pytest.fixture(scope="module")
def entries(registry, tmp_path_factory):
    """entries(repo id) -> {field: entry} of the copied fields."""
    run, done = StoredRun(str(tmp_path_factory.mktemp("facts"))), {}

    def of(repo_id):
        if repo_id not in done:
            done[repo_id] = facts.copied(sources.collect(run, repo_id), registry, repo_id)
        return done[repo_id]
    return of


def copied(record, registry, config=None, requested=None):
    """The copied fields of a record that a test made up."""
    record = dict({"id": "someone/some-model", "sha": "0" * 40, "tags": [], "siblings": []}, **record)
    src = {"record": record, "retrieved": "2026-11-30T12:00:00Z", "config": config,
           "documents": [{"name": "config.json", "status": "fetched" if config is not None else "is not there (HTTP 404)"}]}
    return facts.copied(src, registry, requested or record["id"])


def test_the_granite_example(entries):
    e = entries(GRANITE)
    assert {path: x["value"] for path, x in e.items() if not path.startswith("record.")} == {
        "identity.model_id": GRANITE, "identity.revision": "4009206d5fc95d2e65a7b7633e159d6e97e25d35",
        "identity.developed_by": "ibm", "identity.model_type": "text-generation", "identity.license": "apache-2.0",
        "identity.release_date": "2024-12-06",
        "lineage.base_models": [{"id": "ibm-granite/granite-3.1-8b-base", "relationship": "finetune"}],
        "lineage.successors": ["ibm-granite/granite-3.3-8b-instruct"],
        "specifications.architecture_type": "dense", "specifications.architecture_family": "granite",
        "specifications.num_parameters": 8170848256,
        "specifications.context_length": 131072, "specifications.precision": ["BF16"], "specifications.library": "transformers",
        "specifications.custom_code": False, "specifications.conversational": True,
        "specifications.input_modalities": ["text"], "specifications.output_modalities": ["text"],
        "specifications.reasoning_mode": False, "specifications.tool_use": True,
        "training_context.training_data": None, "access_and_adoption.access_type": "open_weights", "access_and_adoption.gated": "none"}
    assert e["record.schema_version"]["value"] == "2.1" and e["record.registry_revision"]["value"] == "f84e8aec"
    assert e["identity.developed_by"]["document"] == "registry_canonical_models.parquet"
    assert e["training_context.training_data"]["reason"]


def test_how_often_each_field_is_filled_on_the_sample(entries):
    """The counts for the 143 records of the sample."""
    filled = Counter(path for i in FETCHED for path, x in entries(i).items() if x["value"] is not None)
    assert len(FETCHED) == 143
    assert {p: filled[p] for p in ("identity.developed_by", "identity.model_type", "identity.license", "identity.release_date",
                                   "lineage.base_models", "lineage.successors", "specifications.architecture_family",
                                   "specifications.num_parameters", "specifications.context_length", "specifications.precision",
                                   "training_context.training_data")} == {
        "identity.developed_by": 143, "identity.model_type": 126, "identity.license": 106, "identity.release_date": 143,
        "lineage.base_models": 81, "lineage.successors": 3, "specifications.architecture_family": 139,
        "specifications.num_parameters": 130, "specifications.context_length": 137, "specifications.precision": 130,
        "training_context.training_data": 41}
    count = lambda path: Counter(entries(i)[path]["value"] for i in FETCHED)
    assert count("specifications.custom_code") == {False: 136, True: 7}
    assert count("specifications.conversational") == {True: 109, False: 34}
    assert count("access_and_adoption.access_type") == {"open_weights": 141, "unknown": 2}
    assert count("access_and_adoption.gated") == {"none": 139, "auto": 2, "manual": 2}
    assert sum(entries(i)["identity.developed_by"]["value"] != i.split("/")[0] for i in FETCHED) == 10


def test_values_are_bare_and_typed(entries):
    for i in FETCHED:
        for path, x in entries(i).items():
            value = x["value"]
            assert value != "Not specified" and value != [] and value != ""
            if isinstance(value, str):
                assert "(" not in value, (i, path, value)                    # no note in parentheses behind a value
        assert isinstance(entries(i)["specifications.custom_code"]["value"], bool)
        assert type(entries(i)["specifications.num_parameters"]["value"]) in (int, type(None))


def test_packed_weights_give_no_parameter_count_and_no_precision(entries):
    packed = [i for i in FETCHED if "packed" in entries(i)["specifications.num_parameters"].get("reason", "")]
    assert sorted(packed) == ["FINGU-AI/Phi-4-RRStock", "iFaz/llama32_3B_en_emo_2000_stp", "moonshotai/Kimi-K2.5",
                              "nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-NVFP4-QAD", "vhab10/Llama-3.2-Instruct-3B-TIES"]
    assert packed == [i for i in FETCHED if "packed" in entries(i)["specifications.precision"].get("reason", "")]     # the same five
    assert "3301122656" in entries("vhab10/Llama-3.2-Instruct-3B-TIES")["specifications.num_parameters"]["reason"]
    assert entries("vhab10/Llama-3.2-Instruct-3B-TIES")["specifications.precision"] == {"value": None, "filled_by": None, "reason": (
        "an integer data type holds 88% of the stored elements, so the weights are packed and the stored data types "
        "(U8, F16, F32) are not the precision of the weights")}
    assert "(I32, BF16, F32)" in entries("moonshotai/Kimi-K2.5")["specifications.precision"]["reason"]
    # 2% of the stored elements are an integer type here (masks next to the weights), and the count stays
    assert entries("EleutherAI/pythia-6.9b")["specifications.num_parameters"]["value"] == 6857302528 + 134217728


def test_the_tenth_that_decides_on_packed_weights(registry):
    weights = lambda counts: copied({"safetensors": {"parameters": counts, "total": sum(counts.values())}}, registry)
    number = lambda counts: weights(counts)["specifications.num_parameters"]
    precision = lambda counts: weights(counts)["specifications.precision"]
    assert number({"F16": 90, "U8": 10})["value"] == 100 and precision({"F16": 90, "U8": 10})["value"] == ["F16", "U8"]
    assert number({"F16": 89, "U8": 11})["value"] is None and precision({"F16": 89, "U8": 11})["value"] is None
    assert number({"F16": 80, "I32": 6, "U8": 6})["value"] is None       # the integer types count together
    assert precision({"F16": 80, "I32": 6, "U8": 6})["reason"].endswith("the stored data types (F16, I32, U8) are not the precision of the weights")
    assert number({"F16": 100, "BOOL": 50})["value"] == 150 and precision({"F16": 100, "BOOL": 50})["value"] == ["F16", "BOOL"]
    assert copied({}, registry)["specifications.num_parameters"]["reason"] == "the Hub record has no counts of the stored tensors"
    assert copied({}, registry)["specifications.precision"]["reason"] == "the Hub record has no counts of the stored tensors"


def test_precision_lists_the_stored_types_largest_first(entries, registry):
    precision = lambda i: entries(i)["specifications.precision"]["value"]
    assert precision("MaziyarPanahi/calme-3.3-instruct-3b") == ["F32", "BF16"]
    assert precision("Corianas/llama-3-reactor") == ["F16"]              # 2,048 F32 values of 8 billion are left out
    assert precision("EleutherAI/pythia-6.9b") == ["F16", "U8"]          # an integer type that holds 2% is listed
    assert precision("vhab10/Llama-3.2-Instruct-3B-TIES") is None        # packed weights
    assert precision("aaditya/Llama3-OpenBioLLM-70B") is None            # weights in another format, no counts on the record
    mixed = copied({"safetensors": {"parameters": {"F32": 1, "BF16": 99, "F16": 100}, "total": 200}}, registry)
    assert mixed["specifications.precision"]["value"] == ["F16", "BF16"]


def test_the_context_key(entries, registry):
    context = lambda i: (entries(i)["specifications.context_length"]["value"], entries(i)["specifications.context_length"].get("key"))
    assert context(GRANITE) == (131072, "max_position_embeddings")
    assert context("llava-hf/llava-1.5-7b-hf") == (4096, "text_config.max_position_embeddings")
    assert context("DeepAuto-AI/causal_gpt2") == (1024, "n_positions")
    assert context("huggyllama/llama-65b") == (2048, "max_sequence_length")
    assert Counter(entries(i)["specifications.context_length"].get("key") for i in FETCHED) == {
        "max_position_embeddings": 129, "text_config.max_position_embeddings": 4, "n_positions": 2, "max_sequence_length": 2, None: 6}
    assert entries("google/recurrentgemma-2b")["specifications.context_length"]["reason"] == "config.json needs a login (HTTP 401)"
    assert entries("alcholjung/llama3_medical_tuned")["specifications.context_length"]["reason"] == "config.json is not there (HTTP 404)"
    limit = lambda config: copied({}, registry, config)["specifications.context_length"]
    assert limit({"max_position_embeddings": 4096, "n_positions": 1024, "text_config": {"max_position_embeddings": 77}})["value"] == 4096
    assert limit({"n_ctx": 2048, "text_config": {"max_position_embeddings": 8192}})["value"] == 8192
    assert limit({"decoder": {"max_position_embeddings": 512}, "llm_config": {"max_position_embeddings": 512}})["value"] is None
    assert limit({"max_position_embeddings": True})["value"] is None and limit({"max_position_embeddings": "128K"})["value"] is None
    assert limit({"max_position_embeddings": 0, "n_positions": -1})["reason"] == "config.json has no context key"


def test_base_models_are_those_hugging_face_resolves(entries, registry):
    e = entries("CultriX/SeQwence-14Bv3")["lineage.base_models"]                 # three declared, one resolved
    assert e["value"] == [{"id": "CultriX/SeQwence-14Bv1", "relationship": "finetune"}]
    assert e["declared_but_not_listed"] == ["CultriX/SeQwence-14Bv2", "CultriX/Qwestion-14B"]
    e = entries("Magpie-Align/MagpieLM-8B-SFT-v0.1")["lineage.base_models"]      # declared under an older name of the base
    assert e["value"] == [{"id": "meta-llama/Llama-3.1-8B", "relationship": "finetune"}]
    assert entries("iFaz/llama32_3B_en_emo_2000_stp")["lineage.base_models"]["value"] is None
    assert entries("iFaz/llama32_3B_en_emo_2000_stp")["lineage.base_models"]["declared_but_not_listed"] == ["unsloth/llama-3.2-3b-instruct-bnb-4bit"]
    assert sum(len(entries(i)["lineage.base_models"].get("declared_but_not_listed", [])) for i in FETCHED) == 22
    made_up = copied({"tags": ["base_model:gpt2", "base_model:quantized:gpt2", "base_model:someone/else", "base_model:distilled:a/b"]}, registry)
    assert made_up["lineage.base_models"]["value"] == [{"id": "gpt2", "relationship": "quantized"},       # an id without a slash stays
                                                       {"id": "a/b", "relationship": "distilled"}]        # the schema refuses this kind


def test_license_task_date_and_successor_are_copied_as_they_stand(entries, registry):
    hunyuan = entries("tencent/Hunyuan-A13B-Instruct")["identity.license"]           # declared as other, with a name next to it
    assert hunyuan["value"] == "tencent-hunyuan-a13b" and hunyuan["key"] == "cardData.license_name" and hunyuan["declared_as"] == "other"
    assert entries("CultriX/SeQwence-14Bv3")["identity.license"]["reason"] == "the metadata of the README declares no license"
    assert entries("R-I-S-E/RISE-Judge-Qwen2.5-7B")["identity.model_type"]["reason"] == "the Hub record has no task type"
    assert entries("moonshotai/Kimi-K2.5")["lineage.successors"]["value"] == ["moonshotai/Kimi-K2.6"]
    two = copied({"cardData": {"license": ["apache-2.0", "mit"]}, "createdAt": "2024-03-19T23:27:26.000Z"}, registry)
    assert two["identity.license"]["value"] == ["apache-2.0", "mit"]            # not joined, so the schema refuses the card
    assert two["identity.release_date"]["value"] == "2024-03-19"


def test_developer_and_id_come_from_the_registry(entries, registry):
    assert entries("swiss-ai/Apertus-8B-Instruct-2509")["identity.developed_by"]["value"] == "swiss-ai-initiative"
    assert entries("Qwen/Qwen1.5-14B-Chat")["identity.developed_by"]["value"] == "alibaba"
    no_row = entries("google/gemma-3-4b-pt")                                     # one of the old cards, not in the registry
    assert no_row["identity.model_id"]["value"] == "google/gemma-3-4b-pt" and no_row["identity.model_id"]["document"] == "hub_record.json"
    assert no_row["identity.developed_by"]["value"] is None
    assert no_row["identity.developed_by"]["reason"] == "EvalEval's registry has no row for this repository"
    # the Hub answers under another spelling of the id, and the registry holds that spelling
    other_case = entries("nvidia/nvidia-nemotron-nano-9b-v2")
    assert other_case["identity.model_id"]["value"] == "nvidia/NVIDIA-Nemotron-Nano-9B-v2" and "note" not in other_case["identity.model_id"]


def test_only_codes_of_iso_639_count_as_languages():
    codes = lambda i: facts.metadata_languages(record_of(i), LANGUAGES)
    assert codes("NbAiLab/nb-llama-3.1-8B-sft") == (["no", "nb", "nn", "en", "sv", "da"], [])
    assert codes("vhab10/Llama-3.2-Instruct-3B-TIES") == (["en"], [])                         # declared as one word, not as a list
    assert codes("Saxo/Linkbricks-Horizon-AI-Korean-Superb-27B")[1] == ["jp", "cn"]
    assert codes("BSC-LT/salamandra-7b")[1] == ["code", "\\no", "sh"]
    assert codes("microsoft/Phi-3.5-MoE-instruct") == ([], ["multilingual"])
    assert "ceb" in codes("aayanmishra-ml/Atlas-Flash-1.5B-Preview")[0]                       # a three-letter code of ISO 639
    assert codes(GRANITE) == ([], [])
    made_up = {"cardData": {"language": ["EN", " de ", "English", "en-US", False, "en", "mul"]}}
    assert facts.metadata_languages(made_up, LANGUAGES) == (["en", "de"], ["english", "en-us", "false", "mul"])
    left_out = Counter(v for i in FETCHED for v in codes(i)[1])
    assert left_out == {"multilingual": 2, "code": 1, "\\no": 1, "sh": 1, "jp": 1, "cn": 1}


def test_what_counts_as_a_weight_file(entries, registry):
    for name in ("model.safetensors", "model-00001-of-00004.safetensors", "pytorch_model.bin", "pytorch_model-00001-of-00002.bin",
                 "GGUF/some-model.Q4_K_M.gguf", "onnx/model_quantized.onnx", "flax_model.msgpack", "tf_model.h5", "unet/diffusion_pytorch_model.bin"):
        assert facts.is_weight_file(name), name
    for name in ("training_args.bin", "optimizer.pt", "scheduler.pt", "rng_state_0.pth", "checkpoint-500/optimizer.pt", "model/vocab.bin",
                 "tokenizer.model", "tokenizer.json", "config.json", "model.safetensors.index.json", "README.md"):
        assert not facts.is_weight_file(name), name
    access = lambda files, tags=(): copied({"siblings": [{"rfilename": f} for f in files], "tags": list(tags)}, registry)["access_and_adoption.access_type"]
    assert access(["config.json", "training_args.bin", "optimizer.pt"])["value"] == "unknown"       # never closed_weights
    assert access(["config.json", "pytorch_model.bin"])["value"] == "open_weights"
    # the files alone decide, also for a repository that Hugging Face lists as an adapter
    listed_as_adapter = ["base_model:adapter:someone/some-base"]
    assert access(["adapter_config.json", "adapter_model.safetensors"], listed_as_adapter) == {
        "value": "open_weights", "filled_by": "copied", "document": "hub_record.json", "key": "siblings", "weight_files": 1,
        "first": "adapter_model.safetensors"}
    assert access(["adapter_config.json", "README.md"], listed_as_adapter)["note"] == "no weight file among the 2 files of the repository"
    assert entries("rombodawg/Rombos-LLM-V2.5-Qwen-1.5b")["access_and_adoption.access_type"]["note"] == "no weight file among the 2 files of the repository"
    assert entries("aaditya/Llama3-OpenBioLLM-70B")["access_and_adoption.access_type"]["value"] == "open_weights"


def test_the_gate_is_written_none_auto_or_manual(registry):
    """Hugging Face holds false, auto or manual. The card writes none for false."""
    gate = lambda record: copied(record, registry)["access_and_adoption.gated"]
    assert [gate({"gated": g})["value"] for g in (False, "auto", "manual")] == ["none", "auto", "manual"]
    assert gate({})["reason"] == "the Hub record has no approval setting"
    assert gate({"gated": True})["value"] is True                           # not on the list, so the schema refuses the card


def test_conversational_says_whether_a_chat_template_is_shipped(entries, registry):
    assert entries("vhab10/Llama-3.2-Instruct-3B-TIES")["specifications.conversational"]["value"] is False
    assert entries("swiss-ai/Apertus-8B-Instruct-2509")["specifications.conversational"]["value"] is True     # a template file of its own
    no_task = [i for i in FETCHED if entries(i)["specifications.conversational"]["value"] and "conversational" not in record_of(i)["tags"]]
    assert len(no_task) == 12                                               # the 12 that the tag of Hugging Face misses
    named = {"config": {"tokenizer_config": {"chat_template": [{"name": "default", "template": "{{ messages }}"}]}}}
    assert copied(named, registry)["specifications.conversational"]["value"] is True


def test_the_chat_template_of_a_gguf_file_counts(registry):
    """A GGUF repository has no tokenizer configuration. The Hub record gives the template of the file under gguf
    (14 December 2026: until then such a card said that the model is not conversational)."""
    template = "{%- if tools %}{{ tools }}{%- endif %}{%- if enable_thinking %}<think>{%- endif %}{{ messages }}"
    gguf = copied({"gguf": {"total": 1, "architecture": "qwen3", "context_length": 4096, "chat_template": template}}, registry)
    for path in ("specifications.conversational", "specifications.reasoning_mode", "specifications.tool_use"):
        assert gguf[path]["value"] is True and gguf[path]["key"] == "gguf.chat_template", path
    assert facts.templates({"gguf": {"chat_template": template}}) == [template] == facts.gguf_template({"gguf": {"chat_template": template}})
    both = {"gguf": {"chat_template": template}, "config": {"tokenizer_config": {"chat_template": template}}}
    assert facts.templates(both) == [template] and facts.template_key(both) == "config (chat template)"       # listed once
    other = {"gguf": {"chat_template": template}, "config": {"tokenizer_config": {"chat_template": "{{ messages }}"}}}
    assert facts.templates(other) == ["{{ messages }}", template]
    for no_template in ({"gguf": {"total": 1}}, {"gguf": None}, {"gguf": "x"}, {"gguf": {"chat_template": ""}}, {}):
        e = copied(no_template, registry)
        assert e["specifications.conversational"]["value"] is False and e["specifications.conversational"]["key"] == "config (chat template)"
        assert e["specifications.reasoning_mode"] == e["specifications.tool_use"] == {
            "value": None, "filled_by": None, "reason": "the repository ships no chat template"}


def test_the_release_date_is_empty_where_hugging_face_gives_its_placeholder(registry):
    """Hugging Face began to store creation dates on 2 March 2022 at 23:29 UTC and gives that moment for every
    repository made before. Seen as 23:29:04 and 23:29:05 on the records fetched on 10 December 2026."""
    date = lambda created: copied({"createdAt": created}, registry)["identity.release_date"]
    for placeholder in ("2022-03-02T23:29:04.000Z", "2022-03-02T23:29:05.000Z"):
        e = date(placeholder)
        assert e["value"] is None and e["key"] == "createdAt" and placeholder in e["reason"] and "placeholder" in e["reason"]
    assert date("2022-03-02T23:30:00.000Z") == {"value": "2022-03-02", "filled_by": "copied", "document": "hub_record.json", "key": "createdAt"}
    assert date("2022-03-03T09:00:00.000Z")["value"] == "2022-03-03" and date("2024-12-06T10:00:00.000Z")["value"] == "2024-12-06"
    assert date(None) == date("") == {"value": None, "filled_by": None, "reason": "the Hub record has no creation date"}


@pytest.mark.parametrize("words,date", [
    ("April 2024", "2024-04"), ("December 2023", "2023-12"), ("2024-04", "2024-04"), ("2024-04-30", "2024-04"),      # the day is left out
    ("May 1, 2025", "2025-05"), ("Sept. 2024", "2024-09"), ("Dec 2023", "2023-12"), ("  March 12 2024 ", "2024-03"),
    ("2024", None), ("2024-13", None), ("Ma 2024", None), ("Smarch 2024", None), ("mid 2024", None), ("April", None),
    ("April 2024 or so", None), ("February 40, 2024", None), ("12/2023", None)])
def test_dates_in_the_form_of_the_card(words, date):
    assert facts.date_of(words) == date


def test_the_cutoff_line_of_a_chat_template():
    assert facts.cutoff_lines(record_of(GRANITE)) == {"knowledge cutoff date: april 2024": "2024-04"}
    assert facts.cutoff_lines(record_of("swiss-ai/Apertus-8B-Instruct-2509")) == {"knowledge cutoff: 2024-04": "2024-04"}
    assert facts.cutoff_lines(record_of("NbAiLab/nb-llama-3.1-8B-sft")) == {"cutting knowledge date: december 2023": "2023-12"}
    assert facts.cutoff_lines(record_of("CultriX/SeQwence-14Bv3")) == {} and facts.cutoff_lines(record_of("google/recurrentgemma-2b")) == {}
    assert sum(bool(facts.cutoff_lines(record_of(i))) for i in FETCHED) == 8
    assert sum("cutting knowledge date: december 2023" in facts.cutoff_lines(record_of(i)) for i in FETCHED) == 7


def test_the_cutoff_of_a_chat_template_counts_only_as_the_models_own_line():
    template = lambda text: {"config": {"tokenizer_config": {"chat_template": text}}}
    own, llama = template("Knowledge Cutoff Date: April 2024.\nToday's Date: ..."), template("Cutting Knowledge Date: December 2023\n")
    taken = facts.template_cutoff(own, {"a/base": {}}, [])
    assert (taken["value"], taken["line"], taken["compared_with"]) == ("2024-04", "knowledge cutoff date: april 2024", ["a/base"])
    assert facts.template_cutoff(llama, {}, [])["value"] == "2023-12"                         # no base model to compare with
    inherited = facts.template_cutoff(llama, {"a/base": facts.cutoff_lines(llama), "b/base": {}}, [])
    assert inherited["value"] is None and "a/base has the same cutoff line" in inherited["reason"]
    unchecked = facts.template_cutoff(llama, {"b/base": {}}, ["gone/base"])
    assert unchecked["value"] is None and "could not be compared with the base model gone/base" in unchecked["reason"]
    changed = facts.template_cutoff(template("Cutting Knowledge Date: May 2024\n"), {"a/base": facts.cutoff_lines(llama)}, [])
    assert changed["value"] == "2024-05"                                                     # the developers put in a date of their own
    two = template("Knowledge cutoff: 2024-04\n{% else %}Knowledge cutoff: 2023-12\n")
    assert facts.template_cutoff(two, {}, [])["reason"] == "the chat template names several cutoffs (2023-12, 2024-04)"
    assert facts.template_cutoff(template("You are a helpful assistant."), {}, [])["reason"] == "the chat template names no cutoff"
    assert facts.template_cutoff({}, {}, [])["reason"] == "the repository ships no chat template"


# ------------------------------------------------------------------ the fields of version 2.1 (3 December 2026)

def test_the_new_fields_on_the_sample(entries):
    """The counts are those of another script, which counted them on 1 December 2026."""
    count = lambda path: Counter(json.dumps(entries(i)[path]["value"]) for i in FETCHED)
    assert count("specifications.architecture_type") == {'"dense"': 128, '"mixture-of-experts"': 9, "null": 6}
    assert count("specifications.input_modalities") == {'["text"]': 131, "null": 6, '["text", "image"]': 3, '["text", "image", "video"]': 3}
    alone = entries("swiss-ai/Apertus-8B-Instruct-2509")["specifications.input_modalities"]       # a text model with a branch for images in its template
    assert alone["value"] == ["text"] and alone["found_in"] == {"text": ["task text-generation"]}
    assert count("specifications.output_modalities") == {'["text"]': 135, "null": 7, '["image"]': 1}
    assert count("specifications.reasoning_mode") == {"false": 101, "null": 34, "true": 8}
    assert count("specifications.tool_use") == {"false": 61, "true": 48, "null": 34}
    library = count("specifications.library")
    assert library['"transformers"'] == 124 and library["null"] == 14 and sum(library.values()) == 143
    assert entries("black-forest-labs/FLUX.1-dev")["specifications.output_modalities"]["value"] == ["image"]
    vector = entries("intfloat/e5-mistral-7b-instruct")["specifications.output_modalities"]
    assert vector["value"] is None and "vector" in vector["reason"]
    kimi = entries("moonshotai/Kimi-K2.5")
    assert kimi["specifications.input_modalities"]["value"] == ["text", "image", "video"]
    assert kimi["specifications.architecture_type"]["value"] == "mixture-of-experts" and kimi["specifications.architecture_type"]["expert_keys"]
    names = {entries(i)["identity.license"]["value"] for i in FETCHED if entries(i)["identity.license"].get("declared_as") == "other"}
    assert {"tongyi-qianwen", "modified-mit", "nvidia-open-model-license"} <= names and "other" not in names


def test_the_license_name_stands_where_the_license_is_other(registry):
    of = lambda card: copied({"cardData": card}, registry)["identity.license"]
    assert of({"license": "other", "license_name": "NVIDIA Open Model License"})["value"] == "nvidia-open-model-license"
    assert of({"license": "other"})["value"] == "other"
    odd = of({"license": "other", "license_name": "licence (v2)"})              # no form the card can hold
    assert odd["value"] == "other" and "licence (v2)" in odd["note"]
    assert of({"license": "mit", "license_name": "something"})["value"] == "mit"  # a name next to a license ID is not taken
    assert of({})["reason"] == "the metadata of the README declares no license"


def test_dense_needs_the_configuration_and_experts_show_in_either_place(registry):
    kind = lambda record, config=None: copied(record, registry, config)["specifications.architecture_type"]
    assert kind({}, {"model_type": "llama"})["value"] == "dense"
    assert kind({}, {"num_local_experts": 8, "num_experts_per_tok": 2})["value"] == "mixture-of-experts"
    assert kind({}, {"text_config": {"n_routed_experts": 128}})["expert_keys"] == {"text_config.n_routed_experts": 128}
    assert kind({}, {"num_experts": 1})["value"] == "dense"                       # one expert is none
    without = kind({})                                                            # no config.json, as for a gated repository
    assert without["value"] is None and without["reason"] == "config.json is not there (HTTP 404), so it cannot be said whether the model has experts"
    assert kind({"config": {"num_local_experts": 8}})["document"] == "hub_record.json"      # the record shows it without the file
    family = lambda record, config=None: copied(record, registry, config)["specifications.architecture_family"]
    assert family({"config": {"model_type": "qwen2"}})["value"] == "qwen2"
    late = family({}, {"model_type": "nemotron_h"})                               # the record lacks it, config.json has it
    assert late["value"] == "nemotron_h" and late["document"] == "config.json"
    assert family({})["reason"] == "neither the Hub record nor config.json has a model type of the configuration"


def test_reasoning_and_tool_use_are_read_from_the_chat_template(registry):
    def of(template):
        e = copied({"config": {"tokenizer_config": {"chat_template": template}}}, registry)
        return e["specifications.reasoning_mode"]["value"], e["specifications.tool_use"]["value"]
    assert of("{% for m in messages %}{{ m['content'] }}{% endfor %}") == (False, False)
    assert of("{% if enable_thinking %}<think>{% endif %}{{ messages }}") == (True, False)
    assert of("{% if tools %}{{ tools | tojson }}{% endif %}") == (False, True)
    assert of("{{ messages[0]['tools'] }}") == (False, True)                      # definitions as a field of a message
    assert of("{{ content }}</think>") == (True, False)                           # a mark with which reasoning is laid out
    assert of("{{ '</thinking>' }}{{ message.thinking }}") == (False, False)      # no soft switch /think, and a field is no switch
    assert of("{% set system = 'You like thinking about tools.' %}{{ system }}") == (False, False)       # words of a default prompt
    assert of("{{ bos }}{% if '/no_think' in user %}{% endif %}") == (True, False)                        # a soft switch in the user's text
    none = copied({}, registry)
    assert none["specifications.reasoning_mode"]["reason"] == none["specifications.tool_use"]["reason"] == "the repository ships no chat template"


def test_input_and_output_types(registry):
    io = lambda record, config=None: tuple(copied(record, registry, config)[p]["value"]
                                           for p in ("specifications.input_modalities", "specifications.output_modalities"))
    lm = {"config": {"architectures": ["LlamaForCausalLM"]}}
    assert io(dict(lm, pipeline_tag="text-generation")) == (["text"], ["text"])
    assert io(lm) == (["text"], ["text"])                                         # no task, a class that generates text
    assert io(dict(lm, pipeline_tag="image-text-to-text")) == (["text", "image"], ["text"])
    assert io(dict(lm, pipeline_tag="text-generation", tags=["video-text-to-text"])) == (["text", "video"], ["text"])
    assert io(dict(lm, pipeline_tag="text-generation"), {"vision_config": {"x": 1}, "audio_config": {"x": 1}}) == (["text", "image", "audio"], ["text"])
    shown = {"config": {"architectures": ["XForCausalLM"], "tokenizer_config": {"chat_template": "{% if c['type'] == 'image_url' %}<|image|>{% endif %}"}}}
    assert io(shown)[0] == ["text"]                                               # a chat template alone is no sign of an input besides text
    assert io(dict(shown, pipeline_tag="video-text-to-text"))[0] == ["text", "image", "video"]      # next to another sign its types count
    assert io({"pipeline_tag": "text-to-image"}) == (["text"], ["image"])
    assert io({"pipeline_tag": "feature-extraction"}) == (["text"], None)         # a vector, for which the list has no word
    assert io({}) == io({"pipeline_tag": "any-to-any"}) == (None, None)
    where = copied(dict(lm, pipeline_tag="image-text-to-text"), registry)["specifications.input_modalities"]["found_in"]
    assert where == {"image": ["task image-text-to-text"], "text": ["task image-text-to-text"]}


def test_successors_are_a_list_and_the_library_is_copied(registry):
    one = copied({"cardData": {"new_version": "a/b"}, "library_name": "transformers"}, registry)
    assert one["lineage.successors"]["value"] == ["a/b"] and one["specifications.library"]["value"] == "transformers"
    two = copied({"cardData": {"new_version": ["a/b", "a/c"]}}, registry)
    assert two["lineage.successors"]["value"] == ["a/b", "a/c"]
    assert two["specifications.library"]["reason"] == "Hugging Face shows no library for the repository"
