---
base_model:
- Qwen/Qwen2.5-0.5B-Instruct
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

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - layer_range: [0, 12]
    model: Qwen/Qwen2.5-0.5B-Instruct
- sources:
  - layer_range: [12, 24]
    model: Qwen/Qwen2.5-0.5B-Instruct
- sources:
  - layer_range: [0, 24]
    model: Qwen/Qwen2.5-0.5B-Instruct
merge_method: passthrough
dtype: bfloat16

```
