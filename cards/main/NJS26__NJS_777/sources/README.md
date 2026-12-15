---
base_model:
- sthenno-com/miscii-14b-0218
- tanliboy/lambda-qwen2.5-14b-dpo-test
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
* [sthenno-com/miscii-14b-0218](https://huggingface.co/sthenno-com/miscii-14b-0218)
* [tanliboy/lambda-qwen2.5-14b-dpo-test](https://huggingface.co/tanliboy/lambda-qwen2.5-14b-dpo-test)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: sthenno-com/miscii-14b-0218
    layer_range:
    - 0
    - 32
  - model: tanliboy/lambda-qwen2.5-14b-dpo-test
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: sthenno-com/miscii-14b-0218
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
dtype: bfloat16
```
