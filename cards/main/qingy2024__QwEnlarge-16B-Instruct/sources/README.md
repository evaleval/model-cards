---
base_model:
- Qwen/Qwen2.5-14B-Instruct
library_name: transformers
tags:
- mergekit
- merge
language:
- zho
- eng
- fra
- spa
- por
- deu
- ita
- rus
- jpn
- kor
- vie
- tha
- ara
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the Passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - layer_range: [0, 20]
    model: Qwen/Qwen2.5-14B-Instruct
- sources:
  - layer_range: [18, 24]
    model: Qwen/Qwen2.5-14B-Instruct
- sources:
  - layer_range: [22, 48]
    model: Qwen/Qwen2.5-14B-Instruct
merge_method: passthrough
dtype: bfloat16

```
