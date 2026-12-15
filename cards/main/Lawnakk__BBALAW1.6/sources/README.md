---
base_model:
- brgx53/3Blarenegv3-ECE-PRYMMAL-Martial
- Supichi/BBAI_525_Tsu_gZ_Xia0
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
* [brgx53/3Blarenegv3-ECE-PRYMMAL-Martial](https://huggingface.co/brgx53/3Blarenegv3-ECE-PRYMMAL-Martial)
* [Supichi/BBAI_525_Tsu_gZ_Xia0](https://huggingface.co/Supichi/BBAI_525_Tsu_gZ_Xia0)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: Supichi/BBAI_525_Tsu_gZ_Xia0
    layer_range:
    - 0
    - 28
  - model: brgx53/3Blarenegv3-ECE-PRYMMAL-Martial
    layer_range:
    - 0
    - 28
merge_method: slerp
base_model: Supichi/BBAI_525_Tsu_gZ_Xia0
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
