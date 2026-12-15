---
base_model:
- huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated
- huihui-ai/Dolphin3.0-Llama3.1-8B-abliterated
- meditsolutions/Llama-3.1-MedIT-SUN-8B
library_name: transformers
tags:
- mergekit
- merge
license: llama3.1
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [huihui-ai/Dolphin3.0-Llama3.1-8B-abliterated](https://huggingface.co/huihui-ai/Dolphin3.0-Llama3.1-8B-abliterated) as a base.

### Models Merged

The following models were included in the merge:
* [huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated](https://huggingface.co/huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated)
* [meditsolutions/Llama-3.1-MedIT-SUN-8B](https://huggingface.co/meditsolutions/Llama-3.1-MedIT-SUN-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock
models:
  - model: huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated
    parameters:
      weight: 1.0
  - model: meditsolutions/Llama-3.1-MedIT-SUN-8B
    parameters:
      weight: 1.0
base_model: huihui-ai/Dolphin3.0-Llama3.1-8B-abliterated
dtype: bfloat16
normalize: true
chat_template: auto
tokenizer:
  source: union
```