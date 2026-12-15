---
base_model:
- AIDC-AI/Marco-o1
- Sakalti/model-3
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Sakalti/model-3](https://huggingface.co/Sakalti/model-3) as a base.

### Models Merged

The following models were included in the merge:
* [AIDC-AI/Marco-o1](https://huggingface.co/AIDC-AI/Marco-o1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: AIDC-AI/Marco-o1
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Sakalti/model-3
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: bfloat16
```
