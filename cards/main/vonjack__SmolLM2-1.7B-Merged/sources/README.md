---
base_model:
- HuggingFaceTB/SmolLM2-1.7B
- HuggingFaceTB/SmolLM2-1.7B-Instruct
library_name: transformers
tags:
- mergekit
- merge

---
# SmolLM2-1.7B-Merged

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [HuggingFaceTB/SmolLM2-1.7B](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B) as a base.

### Models Merged

The following models were included in the merge:
* [HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: HuggingFaceTB/SmolLM2-1.7B-Instruct
    parameters:
      weight: 1
merge_method: ties
base_model: HuggingFaceTB/SmolLM2-1.7B
parameters:
  normalize: true
  int8_mask: true
dtype: bfloat16

```
