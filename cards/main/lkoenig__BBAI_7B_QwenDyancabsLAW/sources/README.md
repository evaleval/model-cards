---
base_model:
- lkoenig/BBAI_375_QwenDyancabs
- Lawnakk/BBALAW1.61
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
* [lkoenig/BBAI_375_QwenDyancabs](https://huggingface.co/lkoenig/BBAI_375_QwenDyancabs)
* [Lawnakk/BBALAW1.61](https://huggingface.co/Lawnakk/BBALAW1.61)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: lkoenig/BBAI_375_QwenDyancabs
    layer_range:
    - 0
    - 28
  - model: Lawnakk/BBALAW1.61
    layer_range:
    - 0
    - 28
merge_method: slerp
base_model: Lawnakk/BBALAW1.61
parameters:
  t:
  - filter: self_attn
    value:
    - 0
    - 0.5
    - 0.3
    - 0.7
    - 1
  - filter: mlp
    value:
    - 1
    - 0.5
    - 0.7
    - 0.3
    - 0
  - value: 0.5
dtype: bfloat16
```
