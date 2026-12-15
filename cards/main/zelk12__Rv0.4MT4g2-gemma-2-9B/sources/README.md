---
base_model:
- recoilme/recoilme-gemma-2-9B-v0.4
- zelk12/MT4-Gen2-gemma-2-9B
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
* [recoilme/recoilme-gemma-2-9B-v0.4](https://huggingface.co/recoilme/recoilme-gemma-2-9B-v0.4)
* [zelk12/MT4-Gen2-gemma-2-9B](https://huggingface.co/zelk12/MT4-Gen2-gemma-2-9B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: recoilme/recoilme-gemma-2-9B-v0.4
  - model: zelk12/MT4-Gen2-gemma-2-9B
merge_method: slerp
base_model: recoilme/recoilme-gemma-2-9B-v0.4
dtype: bfloat16
parameters:
  t: 0.25
```