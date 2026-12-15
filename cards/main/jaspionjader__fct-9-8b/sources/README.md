---
base_model:
- jaspionjader/fct-7-8b
- jaspionjader/fct-8-8b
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
* [jaspionjader/fct-7-8b](https://huggingface.co/jaspionjader/fct-7-8b)
* [jaspionjader/fct-8-8b](https://huggingface.co/jaspionjader/fct-8-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/fct-7-8b
    layer_range:
    - 0
    - 32
  - model: jaspionjader/fct-8-8b
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/fct-7-8b
parameters:
  t:
  - filter: self_attn
    value:
    - 0.4
    - 0.3
    - 0.2
    - 0.5
    - 0.9
  - filter: mlp
    value:
    - 0.6
    - 0.7
    - 0.8
    - 0.5
    - 0.1
  - value: 0.5
dtype: bfloat16
```
