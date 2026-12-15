---
library_name: transformers
tags:
- mergekit
- merge
license: llama3.1
---
# Hermes-3-Llama-3.1-8B_TIES_with_base_Embeddings_Pre-Initialized_to_Special_Instruct_Tokens

This is a merge of [NousResearch/Hermes-3-Llama-3.1-8B](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B) with its base [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B) (the base model being: the model which the instruct model was fine-tuned on)

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using a custom merged version of meta-llama/Llama-3.1-8B (Llama-3.1-8B-InitializedEmbeddings_with_Hermes-3), where it is pre-initialized to the special tokens for instruction following from its target Instruct model [(NousResearch/Hermes-3-Llama-3.1-8B)](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B). Also the model's merge computations were done in float32, while their resultant model files were stored in bf16. This seems to yield better results merged model-wise. However, more experimentation will need to be conducted to verify this.

The merge was inspired by [Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base](https://huggingface.co/Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base)) TIES merge of [arcee-ai/Llama-3.1-SuperNova-Lite](https://huggingface.co/arcee-ai/Llama-3.1-SuperNova-Lite)  with its base [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B), which improved its benchmarks and intelligence nicely; objectively demonstrating this through OpenLLM Learderboard. 

This merge is twofold: 
* 1) [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B) is Linearly merged with [NousResearch/Hermes-3-Llama-3.1-8B](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B), following the mergekit config recipe of [chargoddard/Meta-Llama-3-8B-InitializedEmbeds](https://huggingface.co/chargoddard/Meta-Llama-3-8B-InitializedEmbeds) to pre-initialize the special tokens for instruction following (and chat template).
* 2) [NousResearch/Hermes-3-Llama-3.1-8B](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B) is TIES merged with Llama-3.1-8B-InitializedEmbeddings_with_Hermes-3 (from the first merge...) with weight = 1 and density = 1.
## Merge Details

* 1) Pre-Initialized special tokens in the base model's embeddings via merging the base with the target Instruct model (following the mergekit recipe that [chargoddard/Meta-Llama-3-8B-InitializedEmbeds](https://huggingface.co/chargoddard/Meta-Llama-3-8B-InitializedEmbeds) lays out)
* 2) TIES merges the target Instruct model with its base, with weight = 1 and density = 1.


### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using /Users/jsarnecki/opt/Workspace/meta-llama/Llama-3.1-8B as a base.

### Models Merged

The following models were included in the merge:
* /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B

### Configuration

The following YAML configuration was used to produce this model:


**Llama-3.1-8B-InitializedEmbeddings_with_Hermes-3 (first merge...):**
```yaml
merge_method: linear
dtype: float32
out_dtype: bfloat16
models:
  - model: /Users/jsarnecki/opt/Workspace/meta-llama/Llama-3.1-8B
    parameters:
      weight: 1.0
  - model: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B 
    parameters:
      weight: 0.0
tokenizer:
  source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
  tokens:
    <|start_header_id|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
    <|end_header_id|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
    <|eot_id|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
    <|begin_of_text|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
    <|end_of_text|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
    <|im_start|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
    <|im_end|>:
      source: /Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B
      force: true
```

**Hermes-3-Llama-3.1-8B_TIES_with_Base (final merge...):**
```yaml
models:
  - model: "/Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B"
    parameters:
      weight: 1
      density: 1

  - model: "/Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B"
    parameters:
      weight: 1
      density: 1
  
merge_method: ties
base_model: "/Users/jsarnecki/opt/mergekit/merges/Llama-3.1-8B-InitializedEmbeddings_with_Hermes-3"
parameters:
  density: 1
  normalize: true
  int8_mask: true
tokenizer_source: "/Users/jsarnecki/opt/Workspace/NousResearch/Hermes-3-Llama-3.1-8B"
dtype: float32
out_dtype: bfloat16

```
