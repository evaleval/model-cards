---
base_model:
- jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B
- jaspionjader/bh-42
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
* [jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B)
* [jaspionjader/bh-42](https://huggingface.co/jaspionjader/bh-42)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/bh-42
    layer_range:
    - 0
    - 32
  - model: jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/bh-42
parameters:
  t:
  - filter: self_attn
    value:
    - 0.13
    - 0.09
    - 0.11
    - 0.12
    - 0.10
  - filter: mlp
    value:
    - 0.10
    - 0.12
    - 0.11
    - 0.09
    - 0.13
  - value: 0.11
dtype: bfloat16

```
