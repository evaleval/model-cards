---
base_model:
- Cran-May/tempmotacilla-cinerea-0308
- Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1
- Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1-alpaca-lora
- suayptalha/Lix-14B-v0.1
- suayptalha/Lamarckvergence-14B
- Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1
library_name: transformers
tags:
- mergekit
- merge
datasets:
- Lunzima/alpaca_like_dataset
license: apache-2.0
language:
- en
- zh
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1](https://huggingface.co/Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1) + [Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1-alpaca-lora](https://huggingface.co/Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1-alpaca-lora) as a base.

### Models Merged

The following models were included in the merge:
* [Cran-May/tempmotacilla-cinerea-0308](https://huggingface.co/Cran-May/tempmotacilla-cinerea-0308)
* [suayptalha/Lix-14B-v0.1](https://huggingface.co/suayptalha/Lix-14B-v0.1)
* [suayptalha/Lamarckvergence-14B](https://huggingface.co/suayptalha/Lamarckvergence-14B)
* [Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1](https://huggingface.co/Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method:     model_stock
base_model:       Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1+Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1-alpaca-lora
tokenizer_source: base
dtype:            bfloat16
parameters:
  int8_mask:      true
models:
  - model:        Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1
  - model:        Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1+Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.1-alpaca-lora
  - model:        Cran-May/tempmotacilla-cinerea-0308
  - model:        suayptalha/Lamarckvergence-14B
  - model:        suayptalha/Lix-14B-v0.1
```