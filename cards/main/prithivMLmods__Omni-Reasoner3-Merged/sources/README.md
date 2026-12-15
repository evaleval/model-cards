---
base_model:
- prithivMLmods/Llama-Doctor-3.2-3B-Instruct
- prithivMLmods/Codepy-Deepthink-3B
- prithivMLmods/Llama-Deepsync-3B
- prithivMLmods/Llama-Sentient-3.2-3B-Instruct
- prithivMLmods/Llama-Magpie-3.2-3B-Instruct
library_name: transformers
tags:
- mergekit
- merge
---
![omni.png](https://cdn-uploads.huggingface.co/production/uploads/65bb837dbfb878f46c77de4c/dTvAZ4d3o3ZbDtG_kk6z3.png)

# **Merge Llama Based** 

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [prithivMLmods/Llama-Deepsync-3B](https://huggingface.co/prithivMLmods/Llama-Deepsync-3B) as a base.

### Models Merged

The following models were included in the merge:
* [prithivMLmods/Llama-Doctor-3.2-3B-Instruct](https://huggingface.co/prithivMLmods/Llama-Doctor-3.2-3B-Instruct)
* [prithivMLmods/Codepy-Deepthink-3B](https://huggingface.co/prithivMLmods/Codepy-Deepthink-3B)
* [prithivMLmods/Llama-Sentient-3.2-3B-Instruct](https://huggingface.co/prithivMLmods/Llama-Sentient-3.2-3B-Instruct)
* [prithivMLmods/Llama-Magpie-3.2-3B-Instruct](https://huggingface.co/prithivMLmods/Llama-Magpie-3.2-3B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: prithivMLmods/Llama-Magpie-3.2-3B-Instruct
  - model: prithivMLmods/Codepy-Deepthink-3B
  - model: prithivMLmods/Llama-Doctor-3.2-3B-Instruct
  - model: prithivMLmods/Llama-Sentient-3.2-3B-Instruct
  - model: prithivMLmods/Llama-Magpie-3.2-3B-Instruct
  - model: prithivMLmods/Llama-Deepsync-3B
merge_method: model_stock
base_model: prithivMLmods/Llama-Deepsync-3B
normalize: true
int8_mask: true
dtype: bfloat16
```
