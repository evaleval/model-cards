---
base_model:
- Sakalti/SJT-0.5B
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
    content: 日本の首都はどこですか？
- messages:
  - role: user
    content: hello!
- messages:
  - role: user
    content: こんにちは！
- messages:
  - role: user
    content: whats is the capital of japan?
- messages:
  - role: user
    content: Who are you?
- messages:
  - role: user
    content: 你好
license: apache-2.0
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
  - layer_range: [0, 6]
    model: Sakalti/SJT-0.5B
- sources:
  - layer_range: [3, 9]
    model: Sakalti/SJT-0.5B
- sources:
  - layer_range: [6, 12]
    model: Sakalti/SJT-0.5B
- sources:
  - layer_range: [9, 15]
    model: Sakalti/SJT-0.5B
- sources:
  - layer_range: [12, 18]
    model: Sakalti/SJT-0.5B
- sources:
  - layer_range: [15, 21]
    model: Sakalti/SJT-0.5B
- sources:
  - layer_range: [18, 24]
    model: Sakalti/SJT-0.5B
dtype: float16
merge_method: passthrough
```
