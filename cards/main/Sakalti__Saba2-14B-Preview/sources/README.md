---
base_model:
- arcee-ai/Virtuoso-Small
- arcee-ai/SuperNova-Medius
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
inference: true
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [arcee-ai/SuperNova-Medius](https://huggingface.co/arcee-ai/SuperNova-Medius) as a base.

### Models Merged

The following models were included in the merge:
* [arcee-ai/Virtuoso-Small](https://huggingface.co/arcee-ai/Virtuoso-Small)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: arcee-ai/Virtuoso-Small
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: arcee-ai/SuperNova-Medius
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```
