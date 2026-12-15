---
base_model:
- Qwen/Qwen2-7B
- Qwen/Qwen2.5-7B
library_name: transformers
tags:
- mergekit
- merge

---
# final_model

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2-7B](https://huggingface.co/Qwen/Qwen2-7B)
* [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: Qwen/Qwen2.5-7B
chat_template: auto
dtype: bfloat16
merge_method: slerp
models:
- model: Qwen/Qwen2-7B
- model: Qwen/Qwen2.5-7B
parameters:
  t:
  - filter: self_attn
    value:
    - 0
    - 0.5
    - 0.3
    - 0.7
    - 1
  - filter: mlp
    value:
    - 1
    - 0.5
    - 0.7
    - 0.3
    - 0
  - value: 0.5

```
