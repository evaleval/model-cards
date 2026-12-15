---
base_model:
- open-thoughts/OpenThinker-7B
- Xiaojian9992024/Qwen2.5-THREADRIPPER-Small
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [open-thoughts/OpenThinker-7B](https://huggingface.co/open-thoughts/OpenThinker-7B)
* [Xiaojian9992024/Qwen2.5-THREADRIPPER-Small](https://huggingface.co/Xiaojian9992024/Qwen2.5-THREADRIPPER-Small)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: open-thoughts/OpenThinker-7B
        layer_range: [0, 28]
      - model: Xiaojian9992024/Qwen2.5-THREADRIPPER-Small
        layer_range: [0, 28]
merge_method: slerp
base_model: Xiaojian9992024/Qwen2.5-THREADRIPPER-Small
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5
dtype: bfloat16
```
