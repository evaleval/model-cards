---
base_model:
- sometimesanotion/Lamarck-14B-v0.7
- sometimesanotion/Qwenvergence-14B-v11
library_name: transformers
tags:
- mergekit
- merge

---
hello
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [sometimesanotion/Qwenvergence-14B-v11](https://huggingface.co/sometimesanotion/Qwenvergence-14B-v11) as a base.

### Models Merged

The following models were included in the merge:
* [sometimesanotion/Lamarck-14B-v0.7](https://huggingface.co/sometimesanotion/Lamarck-14B-v0.7)

### Configuration

The following YAML configuration was used to produce this model:

```yaml




models:
  - model: sometimesanotion/Lamarck-14B-v0.7
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: sometimesanotion/Qwenvergence-14B-v11
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16

```
