---
base_model:
- lunahr/thea-rp-3b-25r
- HarbingerX/Zeitgeist-3b-V1.2
- Hastagaras/L3.2-JametMini-3B-MK.III
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Linear](https://arxiv.org/abs/2203.05482) merge method.

### Models Merged

The following models were included in the merge:
* [lunahr/thea-rp-3b-25r](https://huggingface.co/lunahr/thea-rp-3b-25r)
* [HarbingerX/Zeitgeist-3b-V1.2](https://huggingface.co/HarbingerX/Zeitgeist-3b-V1.2)
* [Hastagaras/L3.2-JametMini-3B-MK.III](https://huggingface.co/Hastagaras/L3.2-JametMini-3B-MK.III)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Hastagaras/L3.2-JametMini-3B-MK.III
    parameters:
      weight: 1.0
  - model: HarbingerX/Zeitgeist-3b-V1.2
    parameters:
      weight: 1.0
  - model: lunahr/thea-rp-3b-25r
    parameters:
      weight: 0.5
merge_method: linear
dtype: float16
```
