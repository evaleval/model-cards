---
base_model:
- grimjim/Magnolia-v3-12B
- intervitens/mini-magnum-12b-v1.1
library_name: transformers
pipeline_tag: text-generation
tags:
- mergekit
- merge
license: apache-2.0
---
# Magnolia-v4-12B

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

The result is a text generation flavor change from v3.

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [grimjim/Magnolia-v3-12B](https://huggingface.co/grimjim/Magnolia-v3-12B)
* [intervitens/mini-magnum-12b-v1.1](https://huggingface.co/intervitens/mini-magnum-12b-v1.1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: grimjim/Magnolia-v3-12B
  - model: intervitens/mini-magnum-12b-v1.1
merge_method: slerp
base_model: grimjim/Magnolia-v3-12B
parameters:
  t:
   - value: 0.2
dtype: bfloat16

```
