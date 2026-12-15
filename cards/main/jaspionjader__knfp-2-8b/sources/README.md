---
base_model:
- jaspionjader/Kosmos-EVAA-v9-TitanFusion-Mix-8B
- jaspionjader/knfp-1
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
* [jaspionjader/Kosmos-EVAA-v9-TitanFusion-Mix-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-v9-TitanFusion-Mix-8B)
* [jaspionjader/knfp-1](https://huggingface.co/jaspionjader/knfp-1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/knfp-1
    layer_range:
    - 0
    - 32
  - model: jaspionjader/Kosmos-EVAA-v9-TitanFusion-Mix-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/knfp-1
parameters:
  t:
  - filter: self_attn
    value:
    - 0.17
    - 0.21
    - 0.25
    - 0.27
    - 0.17
  - filter: mlp
    value:
    - 0.13
    - 0.29
    - 0.25
    - 0.23
    - 0.13
  - value: 0.27
dtype: bfloat16

```
