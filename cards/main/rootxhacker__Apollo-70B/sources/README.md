---
base_model:
- deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- huihui-ai/Llama-3.3-70B-Instruct-abliterated
library_name: transformers
tags:
- mergekit
- merge
license: mit
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [huihui-ai/Llama-3.3-70B-Instruct-abliterated](https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated) as a base.

### Models Merged

The following models were included in the merge:
* [deepseek-ai/DeepSeek-R1-Distill-Llama-70B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: huihui-ai/Llama-3.3-70B-Instruct-abliterated
    #no parameters necessary for base model
  - model: huihui-ai/Llama-3.3-70B-Instruct-abliterated
    parameters:
      density: 0.5
      weight: 0.5
  - model: deepseek-ai/DeepSeek-R1-Distill-Llama-70B
    parameters:
      density: 0.5
      weight: 0.5

merge_method: ties
base_model: huihui-ai/Llama-3.3-70B-Instruct-abliterated
parameters:
  normalize: false
  int8_mask: true
dtype: float16
```