---
base_model:
- zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B
- zelk12/MT3-Gen4-gemma-2-9B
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
* [zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B](https://huggingface.co/zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B)
* [zelk12/MT3-Gen4-gemma-2-9B](https://huggingface.co/zelk12/MT3-Gen4-gemma-2-9B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B
  - model: zelk12/MT3-Gen4-gemma-2-9B
merge_method: slerp
base_model: zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B
dtype: bfloat16
parameters:
  t: 0.25
```