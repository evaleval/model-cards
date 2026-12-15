---
base_model:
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
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Sakalti/SJT-1.5B-Alpha](https://huggingface.co/Sakalti/SJT-1.5B-Alpha)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - layer_range: [0, 14]
    model: Sakalti/SJT-1.5B-Alpha
- sources:
  - layer_range: [7, 21]
    model: Sakalti/SJT-1.5B-Alpha
- sources:
  - layer_range: [14, 28]
    model: Sakalti/SJT-1.5B-Alpha
dtype: float16
merge_method: passthrough
```
