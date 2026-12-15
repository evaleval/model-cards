---
base_model:
- Qwen/Qwen2.5-Coder-7B-Instruct
- Qwen/Qwen2.5-Math-7B-Instruct
- Sakalti/model-3
- bunnycore/Qwen2.5-7B-RRP-1M
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [bunnycore/Qwen2.5-7B-RRP-1M](https://huggingface.co/bunnycore/Qwen2.5-7B-RRP-1M) as a base.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
* [Qwen/Qwen2.5-Math-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct)
* [Sakalti/model-3](https://huggingface.co/Sakalti/model-3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml


models:
  - model: Sakalti/model-3
    parameters:
      weight: 1
      density: 1
  - model: Qwen/Qwen2.5-Math-7B-Instruct
    parameters:
      weight: 1
      density: 1
  - model: Qwen/Qwen2.5-Coder-7B-Instruct
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: bunnycore/Qwen2.5-7B-RRP-1M
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```
