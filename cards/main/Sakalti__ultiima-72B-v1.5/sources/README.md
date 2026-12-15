---
base_model:
- Sakalti/ultiima-72B
- shuttleai/shuttle-3
- newsbang/Homer-v1.0-Qwen2.5-72B
library_name: transformers
tags:
- mergekit
- merge
license: other
license_name: qwen
license_link: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
---
Built With Qwen
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Sakalti/ultiima-72B](https://huggingface.co/Sakalti/ultiima-72B) as a base.

### Models Merged

The following models were included in the merge:
* [shuttleai/shuttle-3](https://huggingface.co/shuttleai/shuttle-3)
* [newsbang/Homer-v1.0-Qwen2.5-72B](https://huggingface.co/newsbang/Homer-v1.0-Qwen2.5-72B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml

models:
  - model: newsbang/Homer-v1.0-Qwen2.5-72B
    parameters:
      weight: 1
      density: 1
  - model: shuttleai/shuttle-3
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Sakalti/ultiima-72B
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```
