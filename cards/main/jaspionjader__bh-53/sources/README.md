---
base_model:
- jaspionjader/bh-52
- jaspionjader/bh-51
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
* [jaspionjader/bh-52](https://huggingface.co/jaspionjader/bh-52)
* [jaspionjader/bh-51](https://huggingface.co/jaspionjader/bh-51)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/bh-52
    layer_range:
    - 0
    - 32
  - model: jaspionjader/bh-51
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/bh-52
parameters:
  t:
  - filter: self_attn
    value:
    - 0.22
    - 0.23
    - 0.21
    - 0.24
    - 0.23
  - filter: mlp
    value:
    - 0.23
    - 0.22
    - 0.24
    - 0.21
    - 0.22
  - value: 0.33
dtype: bfloat16

```
