---
base_model:
- Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1
- Marsouuu/Qwen1_78-ECE-PRYMMAL-Martial
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# merged_model

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1](https://huggingface.co/Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1)
* [Marsouuu/Qwen1_78-ECE-PRYMMAL-Martial](https://huggingface.co/Marsouuu/Qwen1_78-ECE-PRYMMAL-Martial)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1
        layer_range: [0, 28]
      - model: Marsouuu/Qwen1_78-ECE-PRYMMAL-Martial
        layer_range: [0, 28]    
merge_method: slerp
base_model: Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1
parameters:
  t:
    - filter: self_attn
      value: [0, 0.25, 0.5, 0.75, 1]
    - filter: mlp
      value: [1, 0.75, 0.5, 0.25, 0]
    - value: 0.5
dtype: bfloat16

```