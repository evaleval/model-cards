---
base_model:
- Sakalti/Saba1.5-Pro
- Sakalti/SJT-1.5B-Alpha
library_name: transformers
tags:
- mergekit
- merge
inference: true
pipeline_tag: text-generation
widget:
- messages:
  - role: user
    content: こんにちは！
- messages:
  - role: user
    content: 魚を捌くのは難しいですか？
- messages:
  - role: user
    content: ナイジェリアの首都はどこですか？
- messages:
  - role: user
    content: hello!
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Sakalti/Saba1.5-Pro](https://huggingface.co/Sakalti/Saba1.5-Pro) as a base.

### Models Merged

The following models were included in the merge:
* [Sakalti/SJT-1.5B-Alpha](https://huggingface.co/Sakalti/SJT-1.5B-Alpha)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Sakalti/SJT-1.5B-Alpha
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Sakalti/Saba1.5-Pro
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```