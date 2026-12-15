---
base_model:
- flammenai/flammen15-gutenberg-DPO-v1-7B
- Nitral-AI/Visual-LaylelemonMaidRP-7B
- Eric111/CatunaLaserPi
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [flammenai/flammen15-gutenberg-DPO-v1-7B](https://huggingface.co/flammenai/flammen15-gutenberg-DPO-v1-7B) as a base.

### Models Merged

The following models were included in the merge:
* [Nitral-AI/Visual-LaylelemonMaidRP-7B](https://huggingface.co/Nitral-AI/Visual-LaylelemonMaidRP-7B)
* [Eric111/CatunaLaserPi](https://huggingface.co/Eric111/CatunaLaserPi)

### Configuration

The following YAML configuration was used to produce this model:

```yaml

models:
  - model: Nitral-AI/Visual-LaylelemonMaidRP-7B
    parameters:
      density: 0.5
      weight: 0.8
  - model: flammenai/flammen15-gutenberg-DPO-v1-7B
    parameters:
      density: 0.5
      weight: 1.02272727255
  - model: Eric111/CatunaLaserPi
    parameters:
      density: 0.5
      weight: 0.875

merge_method: ties
base_model: flammenai/flammen15-gutenberg-DPO-v1-7B
parameters:
  normalize: true
  int8_mask: true
dtype: bfloat16

```
