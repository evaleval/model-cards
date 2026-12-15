---
base_model:
- Nitral-AI/Captain_BMO-12B
- Nitral-AI/Captain-Eris_Violet-V0.420-12B
library_name: transformers
tags:
- mergekit
- merge
license: other
language:
- en
---
### The following models were included in the merge:
* [Nitral-AI/Captain_BMO-12B](https://huggingface.co/Nitral-AI/Captain_BMO-12B)
* [Nitral-AI/Captain-Eris_Violet-V0.420-12B](https://huggingface.co/Nitral-AI/Captain-Eris_Violet-V0.420-12B)

### The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Nitral-AI/Captain_BMO-12B
        layer_range: [0, 40]
      - model: Nitral-AI/Captain-Eris_Violet-V0.420-12B
        layer_range: [0, 40]
merge_method: slerp
base_model: Nitral-AI/Captain_BMO-12B
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.420
dtype: bfloat16

```