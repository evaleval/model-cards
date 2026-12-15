---
base_model:
- Nexesenex/Llama_3.1_8b_DodoWild_v2.10
- akjindal53244/Llama-3.1-Storm-8B
- Nexesenex/Llama_3.1_8b_Typhoon_v1.03
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [akjindal53244/Llama-3.1-Storm-8B](https://huggingface.co/akjindal53244/Llama-3.1-Storm-8B) as a base.

### Models Merged

The following models were included in the merge:
* [Nexesenex/Llama_3.1_8b_DodoWild_v2.10](https://huggingface.co/Nexesenex/Llama_3.1_8b_DodoWild_v2.10)
* [Nexesenex/Llama_3.1_8b_Typhoon_v1.03](https://huggingface.co/Nexesenex/Llama_3.1_8b_Typhoon_v1.03)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock
models:
  - model: Nexesenex/Llama_3.1_8b_Typhoon_v1.03
    parameters:
      weight: 1.0
  - model: Nexesenex/Llama_3.1_8b_DodoWild_v2.10
    parameters:
      weight: 1.0
base_model: akjindal53244/Llama-3.1-Storm-8B
dtype: bfloat16
normalize: true
chat_template: auto
tokenizer:
  source: union
```
