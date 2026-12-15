---
base_model:
- Sakalti/Saba1.5-Pro
library_name: transformers
tags:
- mergekit
- merge
inference: true
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Sakalti/Saba1.5-Pro](https://huggingface.co/Sakalti/Saba1.5-Pro)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
dtype: bfloat16
merge_method: passthrough
slices:
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [0,8]
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [4,12]
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [8,16]
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [12,20]
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [16,24]
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [20,28]
  - sources:
    - model: Sakalti/Saba1.5-Pro
      layer_range: [20,28]
```
