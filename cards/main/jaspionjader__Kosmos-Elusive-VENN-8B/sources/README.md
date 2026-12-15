---
base_model:
- jaspionjader/Kosmos-VENN-8B
- jaspionjader/Kosmos-Elusive-8b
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
* [jaspionjader/Kosmos-VENN-8B](https://huggingface.co/jaspionjader/Kosmos-VENN-8B)
* [jaspionjader/Kosmos-Elusive-8b](https://huggingface.co/jaspionjader/Kosmos-Elusive-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: jaspionjader/Kosmos-Elusive-8b
    layer_range:
    - 0
    - 32
  - model: jaspionjader/Kosmos-VENN-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: jaspionjader/Kosmos-Elusive-8b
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
