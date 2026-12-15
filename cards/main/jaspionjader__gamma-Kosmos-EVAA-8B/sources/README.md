---
base_model:
- johnsutor/Llama-3-8B-Instruct_breadcrumbs-density-0.1-gamma-0.01
- jaspionjader/Kosmos-EVAA-v12-8B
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
* [johnsutor/Llama-3-8B-Instruct_breadcrumbs-density-0.1-gamma-0.01](https://huggingface.co/johnsutor/Llama-3-8B-Instruct_breadcrumbs-density-0.1-gamma-0.01)
* [jaspionjader/Kosmos-EVAA-v12-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-v12-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: johnsutor/Llama-3-8B-Instruct_breadcrumbs-density-0.1-gamma-0.01
    layer_range:
    - 0
    - 32
  - model: jaspionjader/Kosmos-EVAA-v12-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: johnsutor/Llama-3-8B-Instruct_breadcrumbs-density-0.1-gamma-0.01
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
