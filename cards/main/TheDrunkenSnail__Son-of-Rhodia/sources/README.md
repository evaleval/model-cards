---
base_model:
- Infermatic/MN-12B-Inferor-v0.1
- allura-org/MN-12b-RP-Ink
library_name: transformers
tags:
- mergekit
- merge
license: other
---
### Info ### 

Tested with:

Min-P: 0.1
Temp: 0.5
Repeat Penalty: 1.05
Repeat Penalty Tokens: 256 
Prompt Template: ChatML


# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [Infermatic/MN-12B-Inferor-v0.1](https://huggingface.co/Infermatic/MN-12B-Inferor-v0.1)
* [allura-org/MN-12b-RP-Ink](https://huggingface.co/allura-org/MN-12b-RP-Ink)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: Infermatic/MN-12B-Inferor-v0.1
    layer_range:
    - 0
    - 40
  - model: allura-org/MN-12b-RP-Ink
    layer_range:
    - 0
    - 40
merge_method: slerp
base_model: allura-org/MN-12b-RP-Ink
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