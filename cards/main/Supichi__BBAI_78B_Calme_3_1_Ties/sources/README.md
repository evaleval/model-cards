---
base_model:
- prithivMLmods/Calme-Ties2-78B
- MaziyarPanahi/calme-3.1-instruct-78b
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
* [prithivMLmods/Calme-Ties2-78B](https://huggingface.co/prithivMLmods/Calme-Ties2-78B)
* [MaziyarPanahi/calme-3.1-instruct-78b](https://huggingface.co/MaziyarPanahi/calme-3.1-instruct-78b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: MaziyarPanahi/calme-3.1-instruct-78b
    layer_range:
    - 0
    - 28
  - model: prithivMLmods/Calme-Ties2-78B
    layer_range:
    - 0
    - 28
merge_method: slerp
base_model: MaziyarPanahi/calme-3.1-instruct-78b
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
