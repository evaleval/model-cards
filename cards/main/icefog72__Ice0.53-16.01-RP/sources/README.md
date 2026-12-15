---
base_model: []
library_name: transformers
tags:
- mergekit
- merge

---
# Ice0.53-16.01-RP

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* E:\FModels\Ice0.52.1-16.01-RP
* D:\FModels\Ice0.50.1-16.01-RP

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: D:\FModels\Ice0.50.1-16.01-RP
        layer_range: [0, 32]
      - model: E:\FModels\Ice0.52.1-16.01-RP
        layer_range: [0, 32]

merge_method: slerp
base_model: E:\FModels\Ice0.52.1-16.01-RP
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5 # fallback for rest of tensors
dtype: bfloat16


```
