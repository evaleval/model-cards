---
base_model:
- allknowingroger/Gemmaslerp2-9B
- sam-paech/Darkest-muse-v1
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [allknowingroger/Gemmaslerp2-9B](https://huggingface.co/allknowingroger/Gemmaslerp2-9B)
* [sam-paech/Darkest-muse-v1](https://huggingface.co/sam-paech/Darkest-muse-v1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: allknowingroger/Gemmaslerp2-9B
  - model: sam-paech/Darkest-muse-v1
merge_method: slerp
base_model: allknowingroger/Gemmaslerp2-9B
dtype: bfloat16
parameters:
  t: 0.25
```
