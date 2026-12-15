---
base_model:
- Cran-May/tempemotacilla-messieropuselite12-0308
- Cran-May/tempemotacilla-messieropussm8-0308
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
* [Cran-May/tempemotacilla-messieropuselite12-0308](https://huggingface.co/Cran-May/tempemotacilla-messieropuselite12-0308)
* [Cran-May/tempemotacilla-messieropussm8-0308](https://huggingface.co/Cran-May/tempemotacilla-messieropussm8-0308)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: slerp
base_model: Cran-May/tempemotacilla-messieropussm8-0308
models:
  - model: Cran-May/tempemotacilla-messieropuselite12-0308
  - model: Cran-May/tempemotacilla-messieropussm8-0308
parameters:
  t: 0.5
tokenizer_source: base
dtype: bfloat16
name: merge_model_20250308_4
```
