---
base_model:
- llm-jp/llm-jp-3-3.7b-instruct
- llm-jp/llm-jp-3-3.7b-Instruct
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
- messages:
  - role: user
    content: 貝は砂浜に落ちてるものですか？
- messages:
  - role: user
    content: おはようございます。
- messages:
  - role: user
    content: 錫はどういうものに使われますか？
- messages:
  - role: user
    content: 露骨とあからさまが違う言葉であることを証明してください。
- messages:
  - role: user
    content: 你好
- messages:
  - role: user
    content: 魚を捌くのは難しいですか？
- messages:
  - role: user
    content: Où se trouve Shinjuku ?
- messages:
  - role: user
    content: Bonjour!
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [llm-jp/llm-jp-3-3.7b-instruct](https://huggingface.co/llm-jp/llm-jp-3-3.7b-instruct) as a base.

### Models Merged

The following models were included in the merge:
* [llm-jp/llm-jp-3-3.7b-Instruct](https://huggingface.co/llm-jp/llm-jp-3-3.7b-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml



models:
  - model: llm-jp/llm-jp-3-3.7b-Instruct
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: llm-jp/llm-jp-3-3.7b-instruct
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: float16

```
