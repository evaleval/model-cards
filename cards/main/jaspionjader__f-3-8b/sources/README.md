---
base_model:
- jaspionjader/Kosmos-EVAA-mix-v35-8B
- jaspionjader/f-2-8b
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
* [jaspionjader/Kosmos-EVAA-mix-v35-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-mix-v35-8B)
* [jaspionjader/f-2-8b](https://huggingface.co/jaspionjader/f-2-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/f-2-8b
    layer_range:
    - 0
    - 32
  - model: jaspionjader/Kosmos-EVAA-mix-v35-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/f-2-8b
parameters:
  t:
  - filter: self_attn
    value:
    - 0
    - 0.2
    - 0.1
    - 0.2
    - 0.2
  - filter: mlp
    value:
    - 0.1
    - 0.1
    - 0.2
    - 0.1
    - 0.3
  - value: 0.1
dtype: bfloat16

```
