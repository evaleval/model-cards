# Model card schema, version 2.1

One record per model and revision. The example is ibm-granite/granite-3.1-8b-instruct. The same descriptions stand in the schema file for the program, `model-card-v2.1.schema.json`. The record fields stand last as Card Metadata.

## Identity

| Field | Description | Example |
|---|---|---|
| identity.model_id | Unique identifier of the model, under which its evaluations are also stored. | ibm-granite/granite-3.1-8b-instruct |
| identity.revision | Exact model revision documented by the card, such as a commit ID. | 4009206d5fc95d2e65a7b7633e159d6e97e25d35 |
| identity.developed_by | Organization responsible for developing the model, as a standardized organization ID. | ibm |
| identity.model_type | Primary task type, such as text generation, embeddings, or classification, chosen from a fixed list. | text-generation |
| identity.license | License applying to the model weights, as a standardized license ID, or the name the developers give it where no such ID applies. | apache-2.0 |
| identity.release_date | Known release date of the model. | 2024-12-06 |

## Lineage

| Field | Description | Example |
|---|---|---|
| lineage.base_models | Models used as the basis for this model, each with its relationship, such as fine-tune, adapter, quantization, or merge. | [{"id": "ibm-granite/granite-3.1-8b-base", "relationship": "finetune"}] |
| lineage.successors | Newer models the developers name as replacements for this one. | ["ibm-granite/granite-3.3-8b-instruct"] |

## Specifications

| Field | Description | Example |
|---|---|---|
| specifications.architecture_type | Kind of architecture, chosen from a fixed list: dense or mixture-of-experts. | dense |
| specifications.architecture_family | Model architecture family, such as llama, qwen2, or mistral. | granite |
| specifications.num_parameters | Total parameter count for this model revision. | 8170848256 |
| specifications.context_length | Configured context limit of the model, in tokens. | 131072 |
| specifications.precision | Numerical data type of the stored model weights, including mixed types where relevant. | ["BF16"] |
| specifications.languages | Languages the developers name as supported, as language codes. | ["en", "de", "es", "fr", "ja", "pt", "ar", "cs", "it", "ko", "nl", "zh"] |
| specifications.library | Software library the model is built to run with, such as transformers or diffusers. | transformers |
| specifications.custom_code | Whether running the model requires custom code shipped with the model. | false |
| specifications.conversational | Whether the model is set up for chat-style use. | true |
| specifications.input_modalities | Types of input the model accepts, such as text, image, audio, or video. | ["text"] |
| specifications.output_modalities | Types of output the model produces, such as text or image. | ["text"] |
| specifications.reasoning_mode | Whether the model is set up to reason before answering. | false |
| specifications.tool_use | Whether the model is set up for tool calling. | true |

## Training Context

| Field | Description | Example |
|---|---|---|
| training_context.training_data | Training datasets the developers name, as dataset IDs. | null |
| training_context.training_data_size | Reported amount of training data, with its unit. | null |
| training_context.data_cutoff | Documented date limit of the training data, where available. | 2024-04 |
| training_context.adaptations | Documented adaptation steps, chosen from a fixed list: pretrained only, instruction-tuned, aligned, or distilled. | ["instruction-tuned", "aligned"] |

## Access and Adoption

| Field | Description | Example |
|---|---|---|
| access_and_adoption.access_type | Whether the model weights are openly downloadable or closed. | open_weights |
| access_and_adoption.gated | Whether downloading the weights requires approval, and whether that approval is automatic or manual. | none |

## Documentation Sources

| Field | Description | Example |
|---|---|---|
| links.tech_report | Link to a technical report or paper that describes this exact model. | null |
| links.code_repository | Link to the associated code repository. | ["https://github.com/ibm-granite/granite-3.1-language-models"] |

## Card Metadata

| Field | Description | Example |
|---|---|---|
| record.schema_version | Version of the schema the card follows. | 2.1 |
| record.retrieved_timestamp | Date and time at which the sources for the card were retrieved. | 2026-11-23T02:08:42Z |
| record.registry_revision | Version of the EvalEval entity registry used to resolve the identifiers on the card. | f84e8aec |

## Evaluations

The card holds no evaluation results and no link to them.
