---
base_model:
- tokyo-electron-device-ai/llama3-tedllm-8b-v0
- rinna/llama-3-youko-8b-instruct
library_name: transformers
tags:
- mergekit
- merge
inference: true
license: llama3
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [rinna/llama-3-youko-8b-instruct](https://huggingface.co/rinna/llama-3-youko-8b-instruct) as a base.

### Models Merged

The following models were included in the merge:
* [tokyo-electron-device-ai/llama3-tedllm-8b-v0](https://huggingface.co/tokyo-electron-device-ai/llama3-tedllm-8b-v0)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: tokyo-electron-device-ai/llama3-tedllm-8b-v0
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: rinna/llama-3-youko-8b-instruct
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: bfloat16
```
