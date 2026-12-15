---
base_model:
- Qwen/Qwen2.5-Math-7B
- deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN-Slerp-Unretrained
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B) as a base.

### Models Merged

The following models were included in the merge:
* [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B)
* [netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN-Slerp-Unretrained](https://huggingface.co/netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN-Slerp-Unretrained)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/Qwen2.5-Math-7B
    # no parameters necessary for base model
  - model: netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN-Slerp-Unretrained
    parameters:
      density: 1
      weight: 1
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
    parameters:
      density: 1
      weight: 1
merge_method: ties
base_model: Qwen/Qwen2.5-Math-7B
parameters:
  normalize: true
dtype: float16
```
