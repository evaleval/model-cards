---
base_model:
- google/gemma-2-2b-jpn-it
- zake7749/gemma-2-2b-it-chinese-kyara-dpo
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
* [google/gemma-2-2b-jpn-it](https://huggingface.co/google/gemma-2-2b-jpn-it)
* [zake7749/gemma-2-2b-it-chinese-kyara-dpo](https://huggingface.co/zake7749/gemma-2-2b-it-chinese-kyara-dpo)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: zake7749/gemma-2-2b-it-chinese-kyara-dpo
        layer_range: [0, 26]
      - model: google/gemma-2-2b-jpn-it
        layer_range: [0, 26]    
merge_method: slerp
base_model: zake7749/gemma-2-2b-it-chinese-kyara-dpo
parameters:
  t:
    - filter: self_attn
      value: [0, 0.25, 0.5, 0.75, 1]
    - filter: mlp
      value: [1, 0.75, 0.5, 0.25, 0]
    - value: 0.5
dtype: bfloat16

```