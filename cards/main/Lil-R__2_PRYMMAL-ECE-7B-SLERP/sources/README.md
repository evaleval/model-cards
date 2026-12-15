---
base_model:
- Tsunami-th/Tsunami-0.5x-7B-Instruct
- rombodawg/Rombos-LLM-V2.5-Qwen-7b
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
* [Tsunami-th/Tsunami-0.5x-7B-Instruct](https://huggingface.co/Tsunami-th/Tsunami-0.5x-7B-Instruct)
* [rombodawg/Rombos-LLM-V2.5-Qwen-7b](https://huggingface.co/rombodawg/Rombos-LLM-V2.5-Qwen-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: rombodawg/Rombos-LLM-V2.5-Qwen-7b
        layer_range: [0, 28]
      - model: Tsunami-th/Tsunami-0.5x-7B-Instruct
        layer_range: [0, 28]    
merge_method: slerp
base_model: rombodawg/Rombos-LLM-V2.5-Qwen-7b
parameters:
  t:
    - filter: self_attn
      value: [0, 0.25, 0.5, 0.75, 1]
    - filter: mlp
      value: [1, 0.75, 0.5, 0.25, 0]
    - value: 0.5
dtype: bfloat16

```