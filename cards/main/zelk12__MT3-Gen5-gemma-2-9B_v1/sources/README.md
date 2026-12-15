---
base_model:
- zelk12/MT3-Gen5-MAI-gemma-2-9B_v1
- zelk12/MT3-Gen5-MMGBMU-gemma-2-9B_v1
library_name: transformers
tags:
- mergekit
- merge
license: gemma
pipeline_tag: text-generation
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [zelk12/MT3-Gen5-MAI-gemma-2-9B_v1](https://huggingface.co/zelk12/MT3-Gen5-MAI-gemma-2-9B_v1)
* [zelk12/MT3-Gen5-MMGBMU-gemma-2-9B_v1](https://huggingface.co/zelk12/MT3-Gen5-MMGBMU-gemma-2-9B_v1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: zelk12/MT3-Gen5-MAI-gemma-2-9B_v1
  - model: zelk12/MT3-Gen5-MMGBMU-gemma-2-9B_v1
merge_method: slerp
base_model: zelk12/MT3-Gen5-MAI-gemma-2-9B_v1
dtype: bfloat16
parameters:
  t: 0.25
```