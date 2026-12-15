---
base_model:
- Nexesenex/Llama_3.1_8b_Smarteaz_V1.01
- Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.01
- SentientAGI/Dobby-Mini-Unhinged-Llama-3.1-8B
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

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [SentientAGI/Dobby-Mini-Unhinged-Llama-3.1-8B](https://huggingface.co/SentientAGI/Dobby-Mini-Unhinged-Llama-3.1-8B) as a base.

### Models Merged

The following models were included in the merge:
* [Nexesenex/Llama_3.1_8b_Smarteaz_V1.01](https://huggingface.co/Nexesenex/Llama_3.1_8b_Smarteaz_V1.01)
* [Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.01](https://huggingface.co/Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.01)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock
models:
  - model: Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.01
    parameters:
      weight: 1.0
  - model: Nexesenex/Llama_3.1_8b_Smarteaz_V1.01
    parameters:
      weight: 1.0
base_model: SentientAGI/Dobby-Mini-Unhinged-Llama-3.1-8B
dtype: bfloat16
normalize: true
chat_template: auto
tokenizer:
  source: union
```