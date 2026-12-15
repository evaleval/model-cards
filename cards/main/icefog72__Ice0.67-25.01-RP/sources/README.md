---
base_model: []
library_name: transformers
tags:
- mergekit
- merge

---
# Ice0.67-25.01-RP

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* F:\FModels\daybreak-kunoichi-2dpo-7b
* H:\FModels\Ice0.66-25.01-RP

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: F:\FModels\daybreak-kunoichi-2dpo-7b
        layer_range: [0, 32]
      - model: H:\FModels\Ice0.66-25.01-RP
        layer_range: [0, 32]

merge_method: slerp
base_model: H:\FModels\Ice0.66-25.01-RP
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5 # fallback for rest of tensors
dtype: bfloat16


```
