---
base_model:
- gz987/qwen2.5-7b-cabs-v0.3
- gz987/qwen2.5-7b-cabs-v0.4
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [gz987/qwen2.5-7b-cabs-v0.3](https://huggingface.co/gz987/qwen2.5-7b-cabs-v0.3)
* [gz987/qwen2.5-7b-cabs-v0.4](https://huggingface.co/gz987/qwen2.5-7b-cabs-v0.4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: gz987/qwen2.5-7b-cabs-v0.3
    layer_range:
    - 0
    - 28
  - model: gz987/qwen2.5-7b-cabs-v0.4
    layer_range:
    - 0
    - 28
merge_method: slerp
base_model: gz987/qwen2.5-7b-cabs-v0.4
parameters:
  t:
  - filter: self_attn
    value: 0.5
  - filter: mlp
    value: 0.5
  - value: 0.5
dtype: bfloat16 
```
