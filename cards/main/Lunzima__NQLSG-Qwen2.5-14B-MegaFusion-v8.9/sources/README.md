---
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# NQLSG-Qwen2.5-14B-MegaFusion-v8.9

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the Passthrough merge method using /root/LLM/NQLSG-Qwen2.5-14B-MegaFusion-v8.9-temp as a base.

### Models Merged

The following models were included in the merge:


### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: /root/LLM/NQLSG-Qwen2.5-14B-MegaFusion-v8.9-temp
chat_template: auto
dtype: bfloat16
merge_method: passthrough
parameters:
  int8_mask: 1.0
slices:
- sources:
  - layer_range: [0, 48]
    model: /root/LLM/NQLSG-Qwen2.5-14B-MegaFusion-v8.9-temp
tokenizer:
  source: base
```