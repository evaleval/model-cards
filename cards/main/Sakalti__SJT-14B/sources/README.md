---
base_model:
- djuna/Q2.5-Veltha-14B
- hotmailuser/QwenSlerp2-14B
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
language:
- ja
- en
pipeline_tag: text-generation
inference: true
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [hotmailuser/QwenSlerp2-14B](https://huggingface.co/hotmailuser/QwenSlerp2-14B) as a base.

### Models Merged

The following models were included in the merge:
* [djuna/Q2.5-Veltha-14B](https://huggingface.co/djuna/Q2.5-Veltha-14B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: djuna/Q2.5-Veltha-14B
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: hotmailuser/QwenSlerp2-14B
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```