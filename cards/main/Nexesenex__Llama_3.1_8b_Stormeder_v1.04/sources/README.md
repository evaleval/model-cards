---
base_model:
- meditsolutions/Llama-3.1-MedIT-SUN-8B
- huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated
- akjindal53244/Llama-3.1-Storm-8B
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

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [akjindal53244/Llama-3.1-Storm-8B](https://huggingface.co/akjindal53244/Llama-3.1-Storm-8B) as a base.

### Models Merged

The following models were included in the merge:
* [meditsolutions/Llama-3.1-MedIT-SUN-8B](https://huggingface.co/meditsolutions/Llama-3.1-MedIT-SUN-8B)
* [huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated](https://huggingface.co/huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock
models:
  - model: meditsolutions/Llama-3.1-MedIT-SUN-8B
    parameters:
      weight: 1.0
  - model: huihui-ai/DeepHermes-3-Llama-3-8B-Preview-abliterated
    parameters:
      weight: 1.0
base_model: akjindal53244/Llama-3.1-Storm-8B
dtype: bfloat16
normalize: true
chat_template: auto
tokenizer:
  source: union
```