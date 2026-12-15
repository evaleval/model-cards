---
base_model:
- Qwen/Qwen2.5-Coder-14B-Instruct
- deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- arcee-ai/SuperNova-Medius
- Qwen/Qwen2.5-Coder-14B
library_name: transformers
tags:
- mergekit
- merge

---
# WomboCombo-14B-Coder

There seems to be an issue where it wont stop generating output. I'll see if I can fix it...

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the sce merge method using [Qwen/Qwen2.5-Coder-14B](https://huggingface.co/Qwen/Qwen2.5-Coder-14B) as a base.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-Coder-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct)
* [deepseek-ai/DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B)
* [arcee-ai/SuperNova-Medius](https://huggingface.co/arcee-ai/SuperNova-Medius)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  # Pivot model
  - model: Qwen/Qwen2.5-Coder-14B
  # Target models
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
  - model: Qwen/Qwen2.5-Coder-14B-Instruct
  - model: arcee-ai/SuperNova-Medius
merge_method: sce
base_model: Qwen/Qwen2.5-Coder-14B
parameters:
  select_topk: 1.0
dtype: bfloat16

```
