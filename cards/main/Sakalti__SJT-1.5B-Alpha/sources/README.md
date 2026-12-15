---
base_model:
- Qwen/Qwen2.5-1.5B-Instruct
- Qwen/Qwen2.5-1.5B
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

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [Qwen/Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B) as a base.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/Qwen2.5-1.5B-Instruct
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: Qwen/Qwen2.5-1.5B
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16
```