---
base_model:
- Hastagaras/L3.2-JametMini-3B-MK.III
- Orion-zhen/Reflection-Llama3.2-3B-Instruct
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [Hastagaras/L3.2-JametMini-3B-MK.III](https://huggingface.co/Hastagaras/L3.2-JametMini-3B-MK.III)
* [Orion-zhen/Reflection-Llama3.2-3B-Instruct](https://huggingface.co/Orion-zhen/Reflection-Llama3.2-3B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Orion-zhen/Reflection-Llama3.2-3B-Instruct
        layer_range: [0, 28]
      - model: Hastagaras/L3.2-JametMini-3B-MK.III
        layer_range: [0, 28]
merge_method: slerp
base_model: Orion-zhen/Reflection-Llama3.2-3B-Instruct
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5
dtype: bfloat16
```
