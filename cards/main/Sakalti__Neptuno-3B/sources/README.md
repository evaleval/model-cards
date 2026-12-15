---
base_model:
- Spestly/Athena-1-3B
- Sakalti/Light-3B
library_name: transformers
tags:
- mergekit
- merge
license: other
license_name: qwen-research
inference: true
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Spestly/Athena-1-3B](https://huggingface.co/Spestly/Athena-1-3B) as a base.

### Models Merged

The following models were included in the merge:
* [Sakalti/Light-3B](https://huggingface.co/Sakalti/Light-3B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Sakalti/Light-3B
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Spestly/Athena-1-3B
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```
