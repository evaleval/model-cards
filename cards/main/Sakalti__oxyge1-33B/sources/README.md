---
base_model:
- Qwen/QwQ-32B-Preview
- Qwen/Qwen2.5-32B-Instruct
library_name: transformers
tags:
- mergekit
- merge
inference: true
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Qwen/QwQ-32B-Preview](https://huggingface.co/Qwen/QwQ-32B-Preview) as a base.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/Qwen2.5-32B-Instruct
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Qwen/QwQ-32B-Preview
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: bfloat16
```