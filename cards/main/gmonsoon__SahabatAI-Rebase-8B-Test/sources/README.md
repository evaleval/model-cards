---
base_model:
- GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct
- mlabonne/Daredevil-8B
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
* [GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct](https://huggingface.co/GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct)
* [mlabonne/Daredevil-8B](https://huggingface.co/mlabonne/Daredevil-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct
    layer_range:
    - 0
    - 32
  - model: mlabonne/Daredevil-8B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct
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
