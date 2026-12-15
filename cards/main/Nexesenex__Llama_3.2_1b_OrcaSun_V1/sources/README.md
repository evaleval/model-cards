---
base_model:
- Nexesenex/pankajmathur_orca_mini_v9_6_1B-instruct-Abliterated-LPL
- meditsolutions/Llama-3.2-SUN-1B-chat
library_name: transformers
tags:
- mergekit
- merge
license: llama3.2
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Arcee Fusion](https://arcee.ai) merge method using [Nexesenex/pankajmathur_orca_mini_v9_6_1B-instruct-Abliterated-LPL](https://huggingface.co/Nexesenex/pankajmathur_orca_mini_v9_6_1B-instruct-Abliterated-LPL) as a base.

### Models Merged

The following models were included in the merge:
* [meditsolutions/Llama-3.2-SUN-1B-chat](https://huggingface.co/meditsolutions/Llama-3.2-SUN-1B-chat)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: arcee_fusion
models:
  - model: meditsolutions/Llama-3.2-SUN-1B-chat
    parameters:
      weight: 1.0
base_model: Nexesenex/pankajmathur_orca_mini_v9_6_1B-instruct-Abliterated-LPL
dtype: bfloat16
out_dtype: bfloat16
parameters:
  int8_mask: true
  normalize: true
  rescale: false
chat_template: auto
tokenizer:
  source: union









```