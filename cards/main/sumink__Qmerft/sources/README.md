---
base_model:
- Qwen/Qwen2.5-1.5B
- sumink/Qwenftmodel
library_name: transformers
tags:
- mergekit
- merge

---
# merged6

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B)
* [sumink/Qwenftmodel](https://huggingface.co/sumink/Qwenftmodel)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: Qwen/Qwen2.5-1.5B
dtype: bfloat16
merge_method: slerp
parameters:
  t:
  - filter: self_attn
    value: [0.0, 0.5, 0.3, 0.7, 1.0]
  - filter: mlp
    value: [1.0, 0.5, 0.7, 0.3, 0.0]
  - value: 0.9
slices:
- sources:
  - layer_range: [0, 28]
    model: Qwen/Qwen2.5-1.5B
  - layer_range: [0, 28]
    model: sumink/Qwenftmodel
```
