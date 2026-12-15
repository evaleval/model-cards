"""The schema file: its 32 fields, its fixed lists, what it accepts and what it refuses. The section risks is no
part of the file since 14 December 2026. Its block lives in card.py for the tests that still read the quotations."""
import copy
import json
import os

import jsonschema
import pytest

from conftest import SAMPLE
from modelcards.card import FIELDS, FIELDS_WITH_RISKS, SCHEMA, SCHEMA_WITH_RISKS

# The column Example of schema/model-card-schema-v2.md, in the value formats of the schema, and with the section
# risks that a card had until 1 December 2026. PUBLISHED is the card as the schema file describes it.
EXAMPLE = {
    "identity": {"model_id": "ibm-granite/granite-3.1-8b-instruct", "revision": "4009206d5fc95d2e65a7b7633e159d6e97e25d35",
                 "developed_by": "ibm", "model_type": "text-generation", "license": "apache-2.0", "release_date": "2024-12-06"},
    "lineage": {"base_models": [{"id": "ibm-granite/granite-3.1-8b-base", "relationship": "finetune"}],
                "successors": ["ibm-granite/granite-3.3-8b-instruct"]},
    "specifications": {"architecture_type": "dense", "architecture_family": "granite", "num_parameters": 8170848256,
                       "context_length": 131072, "precision": ["BF16"],
                       "languages": ["en", "de", "es", "fr", "ja", "pt", "ar", "cs", "it", "ko", "nl", "zh"],
                       "library": "transformers", "custom_code": False, "conversational": True,
                       "input_modalities": ["text"], "output_modalities": ["text"], "reasoning_mode": False, "tool_use": True},
    "training_context": {"training_data": None, "training_data_size": None, "data_cutoff": "2024-04",
                         "adaptations": ["instruction-tuned", "aligned"]},
    "access_and_adoption": {"access_type": "open_weights", "gated": "none"},
    "links": {"tech_report": None, "code_repository": ["https://github.com/ibm-granite/granite-3.1-language-models"]},
    "risks": {"documented_qualifications": [
        {"category": "limitation", "quotation": "Although this model can handle multilingual dialog use cases, its performance might not be similar to English tasks.", "heading": "Granite-3.1-8B-Instruct"},
        {"category": "limitation", "quotation": "While this model has been aligned by keeping safety in consideration, the model may in some cases produce inaccurate, biased, or unsafe responses to user prompts.", "heading": "Granite-3.1-8B-Instruct"},
        {"category": "usage-condition", "quotation": "So we urge the community to use this model with proper safety testing and tuning tailored for their specific tasks.", "heading": "Granite-3.1-8B-Instruct"}]},
    "record": {"schema_version": "2.1", "retrieved_timestamp": "2026-11-23T02:08:42Z", "registry_revision": "f84e8aec"},
}
PUBLISHED = {name: block for name, block in EXAMPLE.items() if name != "risks"}
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA)
WITH_RISKS = jsonschema.Draft202012Validator(SCHEMA_WITH_RISKS)


def changed(path, value, card=None):
    card = copy.deepcopy(PUBLISHED if card is None else card)
    card[path.split(".")[0]][path.split(".")[1]] = value
    return card


def test_the_schema_is_a_schema_with_32_fields():
    """29 card fields and 3 record fields (version 2.1, final since 14 December 2026: no draft mark, no section risks)."""
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    assert SCHEMA["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert len(FIELDS) == 32 and len([f for f in FIELDS if not f.startswith("record.")]) == 29
    assert all(block["properties"][name].get("description") for block in SCHEMA["properties"].values() for name in block["properties"])
    assert SCHEMA["properties"]["record"]["properties"]["schema_version"]["const"] == "2.1"
    assert SCHEMA["$id"] == "urn:model-cards:model-card-v2:2.1" and SCHEMA["title"] == "Model card, schema version 2.1"
    assert "draft" not in (SCHEMA["title"] + SCHEMA["description"]).lower() and "risks" not in SCHEMA["description"]
    assert list(SCHEMA["properties"]) == ["identity", "lineage", "specifications", "training_context", "access_and_adoption",
                                          "links", "record"] == SCHEMA["required"]


def test_the_block_for_the_quotations_stands_before_the_record_fields():
    """The section risks as the tests written before 3 December use it: one more field, where the schema file had it."""
    jsonschema.Draft202012Validator.check_schema(SCHEMA_WITH_RISKS)
    assert list(SCHEMA_WITH_RISKS["properties"]) == ["identity", "lineage", "specifications", "training_context",
                                                     "access_and_adoption", "links", "risks", "record"]
    assert len(FIELDS_WITH_RISKS) == 33 and [f for f in FIELDS_WITH_RISKS if f not in FIELDS] == ["risks.documented_qualifications"]
    assert "risks" not in SCHEMA_WITH_RISKS["required"] and "risks" not in SCHEMA["properties"]


def test_the_fixed_lists_are_those_of_hugging_face():
    tags = json.load(open(os.path.join(SAMPLE, "data", "hf-tags", "models-tags-by-type.json")))
    identity, languages = SCHEMA["properties"]["identity"]["properties"], SCHEMA["properties"]["specifications"]["properties"]["languages"]
    assert set(identity["model_type"]["enum"]) == {x["id"] for x in tags["pipeline_tag"]} | {None}
    assert set(identity["license"]["anyOf"][0]["enum"]) == {x["id"].split(":", 1)[1].strip() for x in tags["license"]} | {None}
    codes = set(languages["items"]["enum"])
    assert codes == {x["id"] for x in tags["language"] if x["label"] != x["id"]} - {"mul", "und", "zxx"}
    assert len(codes) == 5461 and len([c for c in codes if len(c) == 2]) == 184 and {"en", "ceb", "nb"} <= codes
    assert not codes & {"multilingual", "code", "jp", "cn", "sh", "mul"}


def test_the_example_of_the_specification_is_a_valid_card():
    assert list(VALIDATOR.iter_errors(PUBLISHED)) == [] and list(WITH_RISKS.iter_errors(EXAMPLE)) == []


def test_every_field_may_be_empty_except_those_that_make_the_record():
    never_empty = {"identity.model_id", "identity.revision", "access_and_adoption.access_type",
                   "record.schema_version", "record.retrieved_timestamp", "record.registry_revision"}
    for path in FIELDS:
        assert VALIDATOR.is_valid(changed(path, None)) == (path not in never_empty), path


@pytest.mark.parametrize("path,value", [
    ("identity.license", ["apache-2.0", "mit"]),                  # two licenses are no license ID
    ("identity.license", "apache-2.0, mit"),
    ("identity.license", "other (tongyi-qianwen)"),
    ("identity.model_type", "chat model"),
    ("identity.release_date", "December 18th, 2024"),
    ("identity.release_date", "2024-12"),
    ("identity.developed_by", ""),
    ("lineage.base_models", []),                                  # an empty field is null, never an empty list
    ("lineage.base_models", [{"id": "ibm-granite/granite-3.1-8b-base", "relationship": "variant"}]),
    ("lineage.base_models", [{"id": "ibm-granite/granite-3.1-8b-base"}]),
    ("lineage.base_models", [{"model_id": "ibm-granite/granite-3.1-8b-base", "relation": "base_model", "kind": "finetune"}]),
    ("lineage.successors", "ibm-granite/granite-3.3-8b-instruct"),          # a list, also for one successor
    ("lineage.successors", []),
    ("identity.license", "NVIDIA Open Model License"),             # the developers' name stands in lowercase with hyphens
    ("specifications.architecture_type", "granite"),               # the family name has its own field
    ("specifications.architecture_type", "moe"),
    ("specifications.architecture_family", ""),
    ("specifications.library", ""),
    ("specifications.input_modalities", ["text", "smell"]),
    ("specifications.input_modalities", "text"),
    ("specifications.output_modalities", []),
    ("specifications.reasoning_mode", "none"),
    ("specifications.tool_use", "yes"),
    ("specifications.num_parameters", "8,170,848,256 parameters (safetensors metadata)"),
    ("specifications.num_parameters", 8.17),
    ("specifications.context_length", "128K"),
    ("specifications.context_length", 0),
    ("specifications.precision", "BF16"),
    ("specifications.precision", ["bf16"]),
    ("specifications.languages", ["en", "multilingual"]),
    ("specifications.languages", ["English"]),
    ("specifications.languages", ["en", "en"]),
    ("specifications.custom_code", "no"),
    ("specifications.conversational", "true"),
    ("training_context.training_data", "HuggingFaceH4/ultrafeedback_binarized"),
    ("training_context.training_data_size", "12T tokens"),
    ("training_context.training_data_size", {"value": 12000000000000, "unit": "megabytes"}),
    ("training_context.training_data_size", {"value": "12T", "unit": "tokens"}),
    ("training_context.data_cutoff", "April 2024"),
    ("training_context.data_cutoff", "Not specified"),
    ("training_context.data_cutoff", "2024-04-15"),                # year and month, the day is left out (14 December 2026)
    ("training_context.adaptations", ["quantized"]),
    ("training_context.adaptations", ["instruction_tuned"]),
    ("training_context.adaptations", "instruction-tuned"),
    ("access_and_adoption.access_type", "weights in the repository"),
    ("access_and_adoption.access_type", "open-weights"),           # the words of Every Eval Ever keep its spelling
    ("access_and_adoption.access_type", None),                     # not known is its word unknown
    ("access_and_adoption.gated", "no"),                           # written none, auto or manual since 14 December 2026
    ("access_and_adoption.gated", False),
    ("links.tech_report", "https://arxiv.org/abs/2408.03541"),
    ("links.tech_report", [{"url": "https://arxiv.org/abs/2408.03541", "about_this_model": True}]),
    ("links.code_repository", ["ibm-granite/granite-3.1-language-models"]),
    ("record.schema_version", "2.0"),
    ("record.schema_version", "2.0-draft"),
    ("record.schema_version", "2.1-draft"),
    ("record.retrieved_timestamp", "2026-11-23T02:08:42+0000"),
    ("record.registry_revision", "f84e8aec552d386c9f609e44bd8124004130f80f"),
])
def test_values_the_schema_refuses(path, value):
    assert not VALIDATOR.is_valid(changed(path, value))


@pytest.mark.parametrize("value", [
    [{"category": "risk", "quotation": "It may be wrong.", "heading": None}],
    [{"category": "limitation", "quotation": "", "heading": None}],
    [{"category": "limitation", "quotation": "It may be wrong."}],                                    # no heading entry
    [{"category": "limitation", "quotation": "It may be wrong.", "heading": ""}],
    ["It may be wrong."],
])
def test_quotations_that_the_block_refuses(value):
    assert not WITH_RISKS.is_valid(changed("risks.documented_qualifications", value, EXAMPLE))


@pytest.mark.parametrize("path,value", [
    ("identity.license", "nvidia-open-model-license"),             # a name the developers give, where no license ID applies
    ("identity.license", "other"),
    ("lineage.successors", ["ibm-granite/granite-3.3-8b-instruct", "ibm-granite/granite-4.0-8b-instruct"]),
    ("specifications.architecture_type", "mixture-of-experts"),
    ("specifications.architecture_family", "qwen3_moe"),
    ("specifications.library", "vllm"),                            # free text, as Hugging Face shows it
    ("specifications.input_modalities", ["text", "image", "audio", "video"]),
    ("specifications.input_modalities", ["text", "pdf"]),          # a word of the registry that code never gives
    ("specifications.output_modalities", ["image"]),
    ("specifications.reasoning_mode", True),
    ("specifications.tool_use", False),
    ("access_and_adoption.gated", "manual"),
    ("access_and_adoption.gated", "none"),
    ("access_and_adoption.access_type", "unknown"),
    ("access_and_adoption.access_type", "closed_weights"),         # a word of the list that code never gives
    ("training_context.data_cutoff", "2024"),                      # a year alone, where the source names no month
])
def test_values_of_the_new_fields_that_the_schema_takes(path, value):
    assert VALIDATOR.is_valid(changed(path, value))


def test_a_card_with_another_field_or_without_one_is_refused():
    extra, missing = copy.deepcopy(PUBLISHED), copy.deepcopy(PUBLISHED)
    extra["identity"]["name"] = "Granite 3.1 8B Instruct"
    del missing["links"]["tech_report"]
    assert not VALIDATOR.is_valid(extra) and not VALIDATOR.is_valid(missing)
    assert not VALIDATOR.is_valid(dict(PUBLISHED, evaluation={"benchmark_scores": []}))


def test_the_schema_file_takes_no_section_risks():
    """The cards are without the risks since 1 December 2026. Since 14 December 2026 the schema file says the same."""
    assert not VALIDATOR.is_valid(EXAMPLE) and not VALIDATOR.is_valid(dict(PUBLISHED, risks={"documented_qualifications": None}))
    for section in SCHEMA["properties"]:
        assert not VALIDATOR.is_valid({name: block for name, block in PUBLISHED.items() if name != section}), section


def test_with_the_block_a_card_may_leave_out_the_section_risks_and_no_other():
    """The schema with the block for the quotations, as the schema file was from 1 to 14 December 2026."""
    assert SCHEMA_WITH_RISKS["required"] == [section for section in SCHEMA_WITH_RISKS["properties"] if section != "risks"]
    for section in SCHEMA_WITH_RISKS["properties"]:
        without = {name: block for name, block in EXAMPLE.items() if name != section}
        assert WITH_RISKS.is_valid(without) == (section == "risks"), section
    for no_section in (None, {}, [], {"documented_qualifications": None, "possible_risks": None}):       # left out means absent
        assert not WITH_RISKS.is_valid(dict(EXAMPLE, risks=no_section))
    assert WITH_RISKS.is_valid(dict(EXAMPLE, risks={"documented_qualifications": None}))                 # read, and nothing found
    assert not WITH_RISKS.is_valid(dict(PUBLISHED, risk=EXAMPLE["risks"]))                               # under another name it is refused


def test_a_section_that_is_on_the_card_has_all_of_its_fields():
    for name, block in SCHEMA_WITH_RISKS["properties"].items():
        assert block["required"] == list(block["properties"]) and block["additionalProperties"] is False, name
        for field in block["properties"]:
            card = copy.deepcopy(EXAMPLE)
            del card[name][field]
            assert not WITH_RISKS.is_valid(card), "%s.%s" % (name, field)
            if name != "risks":
                assert not VALIDATOR.is_valid({k: v for k, v in card.items() if k != "risks"}), "%s.%s" % (name, field)
