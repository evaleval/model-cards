---
base_model:
- zelk12/MT3-Gen4-gemma-2-9B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [zelk12/MT3-Gen4-gemma-2-9B](https://huggingface.co/zelk12/MT3-Gen4-gemma-2-9B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: zelk12/MT3-Gen4-gemma-2-9B
dtype: bfloat16
merge_method: slerp
parameters:
  t: 0.25
slices:
- sources:
  - layer_range: [0, 10]
    model: zelk12/MT3-Gen4-gemma-2-9B
  - layer_range: [31, 41]
    model: zelk12/MT3-Gen4-gemma-2-9B
```
