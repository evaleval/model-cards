---
base_model:
- Youlln/ECE-Qwen0.5B-FT-V2
- Qwen/Qwen2.5-0.5B-Instruct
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
* [Youlln/ECE-Qwen0.5B-FT-V2](https://huggingface.co/Youlln/ECE-Qwen0.5B-FT-V2)
* [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Youlln/ECE-Qwen0.5B-FT-V2
        layer_range: [0, 24]
      - model: Qwen/Qwen2.5-0.5B-Instruct
        layer_range: [0, 24]
merge_method: slerp
base_model: Youlln/ECE-Qwen0.5B-FT-V2
parameters:
  t:
    - value: 0.7  # Ajuste pour prioriser ton modèle
dtype: bfloat16
```