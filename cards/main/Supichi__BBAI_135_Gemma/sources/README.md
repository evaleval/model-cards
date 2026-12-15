---
base_model:
- allknowingroger/Gemma2Slerp2-27B
- allknowingroger/Gemma2Slerp3-27B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [allknowingroger/Gemma2Slerp2-27B](https://huggingface.co/allknowingroger/Gemma2Slerp2-27B)
* [allknowingroger/Gemma2Slerp3-27B](https://huggingface.co/allknowingroger/Gemma2Slerp3-27B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: allknowingroger/Gemma2Slerp2-27B
    layer_range:
    - 0
    - 32
  - model: allknowingroger/Gemma2Slerp3-27B
    layer_range:
    - 0
    - 32
merge_method: slerp
base_model: allknowingroger/Gemma2Slerp3-27B
parameters:
  t:
  - filter: self_attn
    value:
    - 0
    - 0.5
    - 0.3
    - 0.7
    - 1
  - filter: mlp
    value:
    - 1
    - 0.5
    - 0.7
    - 0.3
    - 0
  - value: 0.5
dtype: bfloat16
```
