---
base_model:
- Tsunami-th/Tsunami-0.5x-7B-Instruct
- Qwen/Qwen2.5-Math-7B
library_name: transformers
tags:
- mergekit
- merge

---
# merged_model

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [Tsunami-th/Tsunami-0.5x-7B-Instruct](https://huggingface.co/Tsunami-th/Tsunami-0.5x-7B-Instruct)
* [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Tsunami-th/Tsunami-0.5x-7B-Instruct
        layer_range: [0, 28]
      - model: Qwen/Qwen2.5-Math-7B
        layer_range: [0, 28]    
merge_method: slerp
base_model: Tsunami-th/Tsunami-0.5x-7B-Instruct
parameters:
  t:
    - filter: self_attn
      value: [0, 0.1, 0.2, 0.3, 0.4]  # Influence réduite pour Qwen sur les couches d'attention
    - filter: mlp
      value: [0, 0.15, 0.3, 0.45, 0.6]  # Influence légèrement accrue pour les couches MLP
    - value: 0.2  # Ajustement général pour favoriser Tsunami sur l'ensemble
dtype: bfloat16


```
