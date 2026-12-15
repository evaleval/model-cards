---
base_model:
- grimjim/Gigantes-v1-gemma2-9b-it
- grimjim/Magnolia-v2-Gemma2-8k-9B
library_name: transformers
pipeline_tag: text-generation
tags:
- mergekit
- merge
license: gemma
---
# Magnolia-v3-Gemma2-8k-9B

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [grimjim/Gigantes-v1-gemma2-9b-it](https://huggingface.co/grimjim/Gigantes-v1-gemma2-9b-it)
* [grimjim/Magnolia-v2-Gemma2-8k-9B](https://huggingface.co/grimjim/Magnolia-v2-Gemma2-8k-9B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: grimjim/Magnolia-v2-Gemma2-8k-9B
  - model: grimjim/Gigantes-v1-gemma2-9b-it
merge_method: slerp
base_model: grimjim/Magnolia-v2-Gemma2-8k-9B
parameters:
  t:
   - value: 0.001
dtype: bfloat16

```
