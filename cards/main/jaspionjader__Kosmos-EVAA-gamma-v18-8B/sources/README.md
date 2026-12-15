---
base_model:
- jaspionjader/gamma-Kosmos-EVAA-v3-8B
- jaspionjader/Kosmos-EVAA-gamma-v17-8B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [jaspionjader/gamma-Kosmos-EVAA-v3-8B](https://huggingface.co/jaspionjader/gamma-Kosmos-EVAA-v3-8B)
* [jaspionjader/Kosmos-EVAA-gamma-v17-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-gamma-v17-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/Kosmos-EVAA-gamma-v17-8B
    layer_range:
    - 0
    - 32
  - model: jaspionjader/gamma-Kosmos-EVAA-v3-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/Kosmos-EVAA-gamma-v17-8B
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
