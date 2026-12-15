---
base_model:
- rombodawg/Rombos-LLM-V2.5-Qwen-32b
- Sakalti/Oxyge1-33B
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [rombodawg/Rombos-LLM-V2.5-Qwen-32b](https://huggingface.co/rombodawg/Rombos-LLM-V2.5-Qwen-32b) as a base.

### Models Merged

The following models were included in the merge:
* [Sakalti/Oxyge1-33B](https://huggingface.co/Sakalti/Oxyge1-33B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Sakalti/Oxyge1-33B
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: rombodawg/Rombos-LLM-V2.5-Qwen-32b
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: bfloat16
```
