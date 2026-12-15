---
base_model:
- arcee-ai/SuperNova-Medius
- sometimesanotion/Lamarck-14B-v0.7
- arcee-ai/Virtuoso-Small
- sometimesanotion/Qwen2.5-14B-Vimarckoso-v3
- sometimesanotion/Qwenvergence-14B-v10
- deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SCE](https://arxiv.org/abs/2408.07990) merge method using [sometimesanotion/Lamarck-14B-v0.7](https://huggingface.co/sometimesanotion/Lamarck-14B-v0.7) as a base.

### Models Merged

The following models were included in the merge:
* [arcee-ai/SuperNova-Medius](https://huggingface.co/arcee-ai/SuperNova-Medius)
* [arcee-ai/Virtuoso-Small](https://huggingface.co/arcee-ai/Virtuoso-Small)
* [sometimesanotion/Qwen2.5-14B-Vimarckoso-v3](https://huggingface.co/sometimesanotion/Qwen2.5-14B-Vimarckoso-v3)
* [sometimesanotion/Qwenvergence-14B-v10](https://huggingface.co/sometimesanotion/Qwenvergence-14B-v10)
* [deepseek-ai/DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: arcee-ai/SuperNova-Medius
    parameters:
      select_topk: 0.00625
  - model: arcee-ai/Virtuoso-Small
    parameters:
      select_topk: 0.00625
  - model: sometimesanotion/Qwen2.5-14B-Vimarckoso-v3
    parameters:
      select_topk: 0.00625
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
    parameters:
      select_topk: 0.00625
  - model: sometimesanotion/Qwenvergence-14B-v10
    parameters:
      select_topk: 0.275
merge_method: sce
base_model: sometimesanotion/Lamarck-14B-v0.7
tokenizer_source:    base
dtype:               float32
out_dtype:           bfloat16
```
