---
base_model:
- DreadPoor/UNTESTED-VENN_1.2-8B-Model_Stock
- Khetterman/Kosmos-8B-v1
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
* [DreadPoor/UNTESTED-VENN_1.2-8B-Model_Stock](https://huggingface.co/DreadPoor/UNTESTED-VENN_1.2-8B-Model_Stock)
* [Khetterman/Kosmos-8B-v1](https://huggingface.co/Khetterman/Kosmos-8B-v1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: Khetterman/Kosmos-8B-v1
    layer_range:
    - 0
    - 32
  - model: DreadPoor/UNTESTED-VENN_1.2-8B-Model_Stock
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: Khetterman/Kosmos-8B-v1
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
