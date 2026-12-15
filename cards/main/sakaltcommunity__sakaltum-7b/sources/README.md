---
base_model:
- SakanaAI/EvoLLM-JP-A-v1-7B
- Rakuten/RakutenAI-7B-instruct
library_name: transformers
tags:
- mergekit
- merge
license: mit
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [SakanaAI/EvoLLM-JP-A-v1-7B](https://huggingface.co/SakanaAI/EvoLLM-JP-A-v1-7B) as a base.

### Models Merged

The following models were included in the merge:
* [Rakuten/RakutenAI-7B-instruct](https://huggingface.co/Rakuten/RakutenAI-7B-instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Rakuten/RakutenAI-7B-instruct
    parameters:
      weight: 1
      density: 1
merge_method: ties
base_model: SakanaAI/EvoLLM-JP-A-v1-7B
parameters:
  weight: 1
  density: 1
  normalize: true
  int8_mask: true
dtype: bfloat16
```
