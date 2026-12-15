---
base_model:
- SakanaAI/TinySwallow-1.5B-Instruct
- Sakalti/SJT-1.5B-Alpha
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Sakalti/SJT-1.5B-Alpha](https://huggingface.co/Sakalti/SJT-1.5B-Alpha) as a base.

### Models Merged

The following models were included in the merge:
* [SakanaAI/TinySwallow-1.5B-Instruct](https://huggingface.co/SakanaAI/TinySwallow-1.5B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml


models:
  - model: SakanaAI/TinySwallow-1.5B-Instruct
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Sakalti/SJT-1.5B-Alpha
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16

```
