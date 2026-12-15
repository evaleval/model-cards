---
base_model:
- AIDC-AI/marco-o1
- Qwen/Qwen2.5-7B
- rombodawg/Rombos-LLM-V2.5-Qwen-7b
library_name: transformers
tags:
- mergekit
- merge
language:
- en 
- zh 
- fr
- es
- pt 
- de
- it
- ru
- ja
- ko
- vi
- th
- ar
- fa
- he
- tr
- cs
- pl
- hi
- bn
- ur
- id
- ms
- lo
- my
- ceb
- km
- tl
- nl
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B) as a base.

### Models Merged

The following models were included in the merge:
* [AIDC-AI/marco-o1](https://huggingface.co/AIDC-AI/marco-o1)
* [rombodawg/Rombos-LLM-V2.5-Qwen-7b](https://huggingface.co/rombodawg/Rombos-LLM-V2.5-Qwen-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: rombodawg/Rombos-LLM-V2.5-Qwen-7b
  - model: AIDC-AI/marco-o1
merge_method: model_stock
base_model: Qwen/Qwen2.5-7B
parameters:
  normalize: false
  int8_mask: true
dtype: bfloat16
```
