---
base_model:
- jaspionjader/slu-28
- jaspionjader/slu-25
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
* [jaspionjader/slu-28](https://huggingface.co/jaspionjader/slu-28)
* [jaspionjader/slu-25](https://huggingface.co/jaspionjader/slu-25)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/slu-25
    layer_range:
    - 0
    - 32
  - model: jaspionjader/slu-28
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/slu-25
parameters:
  t:
  - filter: self_attn
    value:
    - 0.13
    - 0.14
    - 0.17
    - 0.20
    - 0.17
  - filter: mlp
    value:
    - 0.17
    - 0.20
    - 0.17
    - 0.14
    - 0.13
  - value: 0.07
dtype: bfloat16

```
