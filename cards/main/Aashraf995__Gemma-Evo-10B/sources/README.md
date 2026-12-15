---
base_model:
- allknowingroger/GemmaSlerp2-9B
- gmonsoon/gemma2-9b-sahabatai-v1-instruct-BaseTIES
- allknowingroger/GemmaSlerp5-10B
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [allknowingroger/GemmaSlerp5-10B](https://huggingface.co/allknowingroger/GemmaSlerp5-10B) as a base.

### Models Merged

The following models were included in the merge:
* [allknowingroger/GemmaSlerp2-9B](https://huggingface.co/allknowingroger/GemmaSlerp2-9B)
* [gmonsoon/gemma2-9b-sahabatai-v1-instruct-BaseTIES](https://huggingface.co/gmonsoon/gemma2-9b-sahabatai-v1-instruct-BaseTIES)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: allknowingroger/GemmaSlerp5-10B
  - model: gmonsoon/gemma2-9b-sahabatai-v1-instruct-BaseTIES
  - model: allknowingroger/GemmaSlerp2-9B
merge_method: model_stock
base_model: allknowingroger/GemmaSlerp5-10B
normalize: false
int8_mask: true
dtype: bfloat16

```