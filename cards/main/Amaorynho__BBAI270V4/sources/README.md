---
base_model:
- Qwen/Qwen2.5-Math-7B
- Qwen/Qwen2.5-7B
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
* [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B)
* [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/Qwen2.5-7B
    parameters:
      weight: 0.5
  - model: Qwen/Qwen2.5-Math-7B
    parameters:
      weight: 0.5
merge_method: slerp
base_model: Qwen/Qwen2.5-7B
dtype: bfloat16
parameters:
  normalize: true
  density: 0.8
  t: 0.5
out_dir: ./merged-Qwen-Math
```
