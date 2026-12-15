---
base_model:
- CultriX/Qwen2.5-14B-Wernicke
- arcee-ai/SuperNova-Medius
- sometimesanotion/Qwen2.5-14B-Vimarckoso-v3
- deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- sometimesanotion/Lamarck-14B-v0.7
- sometimesanotion/Qwenvergence-14B-v10-DS
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SCE](https://arxiv.org/abs/2408.07990) merge method using [CultriX/Qwen2.5-14B-Wernicke](https://huggingface.co/CultriX/Qwen2.5-14B-Wernicke) as a base.

### Models Merged

The following models were included in the merge:
* [arcee-ai/SuperNova-Medius](https://huggingface.co/arcee-ai/SuperNova-Medius)
* [sometimesanotion/Qwen2.5-14B-Vimarckoso-v3](https://huggingface.co/sometimesanotion/Qwen2.5-14B-Vimarckoso-v3)
* [deepseek-ai/DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B)
* [sometimesanotion/Lamarck-14B-v0.7](https://huggingface.co/sometimesanotion/Lamarck-14B-v0.7)
* [sometimesanotion/Qwenvergence-14B-v10-DS](https://huggingface.co/sometimesanotion/Qwenvergence-14B-v10-DS)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: sometimesanotion/Lamarck-14B-v0.7
    parameters:
      select_topk: 1.0
  - model: arcee-ai/SuperNova-Medius
    parameters:
      select_topk: 0.003125
  - model: sometimesanotion/Qwen2.5-14B-Vimarckoso-v3
    parameters:
      select_topk: 0.00625
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
    parameters:
      select_topk: 0.003125
  - model: sometimesanotion/Qwenvergence-14B-v10-DS
    parameters:
      select_topk: 0.275
merge_method: sce
base_model: CultriX/Qwen2.5-14B-Wernicke
tokenizer:
  source: sometimesanotion/Lamarck-14B-v0.7
dtype:               float32
out_dtype:           bfloat16

```
