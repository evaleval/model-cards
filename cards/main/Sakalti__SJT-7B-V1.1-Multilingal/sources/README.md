---
base_model:
- lightblue/DeepSeek-R1-Distill-Qwen-7B-Multilingual
- Sakalti/SJT-7B-V1.1
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Sakalti/SJT-7B-V1.1](https://huggingface.co/Sakalti/SJT-7B-V1.1) as a base.

### Models Merged

The following models were included in the merge:
* [lightblue/DeepSeek-R1-Distill-Qwen-7B-Multilingual](https://huggingface.co/lightblue/DeepSeek-R1-Distill-Qwen-7B-Multilingual)

### Configuration

The following YAML configuration was used to produce this model:

```yaml

models:
  - model: lightblue/DeepSeek-R1-Distill-Qwen-7B-Multilingual
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Sakalti/SJT-7B-V1.1
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```
