---
base_model:
- Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview
- gz987/qwen2.5-7b-cabs-v0.3
library_name: transformers
tags:
- mergekit
- merge
license: mit
language:
- en
pipeline_tag: text-generation
---
# Merged Model

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview](https://huggingface.co/Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview)
* [gz987/qwen2.5-7b-cabs-v0.3](https://huggingface.co/gz987/qwen2.5-7b-cabs-v0.3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview
        layer_range: [0, 28]
      - model: gz987/qwen2.5-7b-cabs-v0.3
        layer_range: [0, 28]
merge_method: slerp
base_model: Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5
dtype: bfloat16

```