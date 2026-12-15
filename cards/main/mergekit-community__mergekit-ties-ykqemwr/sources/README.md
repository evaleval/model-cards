---
base_model:
- inflatebot/MN-12B-Mag-Mell-R1
- bamec66557/VICIOUS_MESH-12B-OMEGA
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [inflatebot/MN-12B-Mag-Mell-R1](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1) as a base.

### Models Merged

The following models were included in the merge:
* [bamec66557/VICIOUS_MESH-12B-OMEGA](https://huggingface.co/bamec66557/VICIOUS_MESH-12B-OMEGA)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: inflatebot/MN-12B-Mag-Mell-R1
    #no parameters necessary for base model
  - model: bamec66557/VICIOUS_MESH-12B-OMEGA
    parameters:
      density: 1
      weight: 1
  - model: inflatebot/MN-12B-Mag-Mell-R1
    parameters:
      density: 0.7
      weight: 1

merge_method: ties
base_model: inflatebot/MN-12B-Mag-Mell-R1
parameters:
  normalize: true
  int8_mask: true
dtype: float16
```
