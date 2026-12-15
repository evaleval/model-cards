---
base_model:
- jaspionjader/dp-6-8b
- jaspionjader/f-9-8b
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
* [jaspionjader/dp-6-8b](https://huggingface.co/jaspionjader/dp-6-8b)
* [jaspionjader/f-9-8b](https://huggingface.co/jaspionjader/f-9-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/dp-6-8b
    layer_range:
    - 0
    - 32
  - model: jaspionjader/f-9-8b
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/dp-6-8b
parameters:
  t:
  - filter: self_attn
    value:
    - 0.2
    - 0.4
    - 0.1
    - 0.6
    - 0.8
  - filter: mlp
    value:
    - 0.8
    - 0.6
    - 0.9
    - 0.4
    - 0.2
  - value: 0.5
dtype: bfloat16
```
