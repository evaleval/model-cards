---
base_model:
- rombodawg/Meta-Llama-3.1-8B-reuploaded
- Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base
- Etherll/Hermes-3-Llama-3.1-8B-adapter
- Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base
library_name: transformers
tags:
- mergekit
- merge
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [rombodawg/Meta-Llama-3.1-8B-reuploaded](https://huggingface.co/rombodawg/Meta-Llama-3.1-8B-reuploaded) as a base.

### Models Merged

The following models were included in the merge:
* [Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base](https://huggingface.co/Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base) + [Etherll/Hermes-3-Llama-3.1-8B-adapter](https://huggingface.co/Etherll/Hermes-3-Llama-3.1-8B-adapter)
* [Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base](https://huggingface.co/Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base)

### Configuration

The following YAML configuration was used to produce this model:

```yaml

models:
  - model: Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base+Etherll/Hermes-3-Llama-3.1-8B-adapter
    parameters:
      weight: 1
  - model: Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base
    parameters:
      weight: 1
merge_method: ties
base_model: rombodawg/Meta-Llama-3.1-8B-reuploaded
parameters:
  normalize: true
  int8_mask: true
dtype: bfloat16
tokenizer_source: Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base

```
