---
base_model:
- Sakalti/SJT-0.5B
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
inference: true
language:
- en
widget:
  - messages:
      - role: user
        content: こんにちは！
  - messages:
      - role: user
        content: Guten Tag!
  - messages:
      - role: user
        content: hello!
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Sakalti/SJT-0.5B](https://huggingface.co/Sakalti/SJT-0.5B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [0, 24]
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [0, 24]
merge_method: passthrough
dtype: float16

```
