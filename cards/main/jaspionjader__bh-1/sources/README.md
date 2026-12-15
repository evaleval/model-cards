---
base_model:
- jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
- refuelai/Llama-3-Refueled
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
* [jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B)
* [refuelai/Llama-3-Refueled](https://huggingface.co/refuelai/Llama-3-Refueled)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
    layer_range:
    - 0
    - 32
  - model: refuelai/Llama-3-Refueled
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
parameters:
  t:
  - filter: self_attn
    value:
    - 0.13
    - 0.95
    - 0.97
    - 0.96
    - 0.15
  - filter: mlp
    value:
    - 0.15
    - 0.99
    - 0.97
    - 0.98
    - 0.13
  - value: 0.17
dtype: bfloat16

```
