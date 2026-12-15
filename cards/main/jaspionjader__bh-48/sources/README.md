---
base_model:
- jaspionjader/bh-46
- jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B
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
* [jaspionjader/bh-46](https://huggingface.co/jaspionjader/bh-46)
* [jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/bh-46
    layer_range:
    - 0
    - 32
  - model: jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/bh-46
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
