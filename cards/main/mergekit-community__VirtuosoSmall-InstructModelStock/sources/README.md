---
base_model:
- rombodawg/Rombos-LLM-V2.6-Qwen-14b
- arcee-ai/Virtuoso-Small
- v000000/Qwen2.5-Lumen-14B
- sthenno-com/miscii-14b-1028
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [arcee-ai/Virtuoso-Small](https://huggingface.co/arcee-ai/Virtuoso-Small) as a base.

### Models Merged

The following models were included in the merge:
* [rombodawg/Rombos-LLM-V2.6-Qwen-14b](https://huggingface.co/rombodawg/Rombos-LLM-V2.6-Qwen-14b)
* [v000000/Qwen2.5-Lumen-14B](https://huggingface.co/v000000/Qwen2.5-Lumen-14B)
* [sthenno-com/miscii-14b-1028](https://huggingface.co/sthenno-com/miscii-14b-1028)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
name:                VirtuosoSmall-InstructModelStock # Compare results for mergekit-community/mergekit-della-zgowfmf
merge_method:        model_stock
base_model:          arcee-ai/Virtuoso-Small
tokenizer_source:    arcee-ai/Virtuoso-Small
parameters:
  int8_mask:         true
  normalize:         true
  rescale:           false
models:
  - model:           arcee-ai/Virtuoso-Small
  - model:           rombodawg/Rombos-LLM-V2.6-Qwen-14b
  - model:           sthenno-com/miscii-14b-1028
  - model:           v000000/Qwen2.5-Lumen-14B
dtype:               bfloat16
out_dtype:           bfloat16

```
