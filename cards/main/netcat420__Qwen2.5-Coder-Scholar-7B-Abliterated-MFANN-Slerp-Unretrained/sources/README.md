---
base_model:
- netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN
- huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN](https://huggingface.co/netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN)
* [huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated](https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
        layer_range: [0, 28]
      - model: netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN
        layer_range: [0, 28]
merge_method: slerp
base_model: huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5 # fallback for rest of tensors
dtype: float16
```
