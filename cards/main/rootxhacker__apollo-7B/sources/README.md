---
base_model:
- Qwen/Qwen2.5-7B-Instruct-1M
- deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
library_name: transformers
tags:
- mergekit
- merge
license: mit
language:
- en
pipeline_tag: text-generation
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Qwen/Qwen2.5-7B-Instruct-1M](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M) as a base.

### Models Merged

The following models were included in the merge:
* [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/Qwen2.5-7B-Instruct-1M
    #no parameters necessary for base model
  - model: Qwen/Qwen2.5-7B-Instruct-1M
    parameters:
      density: 0.5
      weight: 0.5
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-7B  
    parameters:
      density: 0.5
      weight: 0.5

merge_method: ties
base_model: Qwen/Qwen2.5-7B-Instruct-1M
parameters:
  normalize: false
  int8_mask: true
dtype: float16
```