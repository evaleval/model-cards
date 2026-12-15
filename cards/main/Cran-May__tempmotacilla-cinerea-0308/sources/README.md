---
base_model:
- Cran-May/merge_model_20250308_1
- Cran-May/merge_model_20250308_2
- Cran-May/merge_model_20250308_4
- Cran-May/merge_model_20250308_3
- Cran-May/tempemotacilla-miscii0218-0302
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Cran-May/tempemotacilla-miscii0218-0302](https://huggingface.co/Cran-May/tempemotacilla-miscii0218-0302) as a base.

### Models Merged

The following models were included in the merge:
* [Cran-May/merge_model_20250308_1](https://huggingface.co/Cran-May/merge_model_20250308_1)
* [Cran-May/merge_model_20250308_2](https://huggingface.co/Cran-May/merge_model_20250308_2)
* [Cran-May/merge_model_20250308_4](https://huggingface.co/Cran-May/merge_model_20250308_4)
* [Cran-May/merge_model_20250308_3](https://huggingface.co/Cran-May/merge_model_20250308_3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: slerp
base_model: Cran-May/tempemotacilla-messieropussm8-0308
models:
  - model: Cran-May/tempemotacilla-miscii0218-0302
  - model: Cran-May/tempemotacilla-messieropussm8-0308
parameters:
  t: 0.4
dtype: bfloat16
name: merge_model_1
---
merge_method: breadcrumbs_ties
base_model: Cran-May/tempemotacilla-miscii0218-0302
tokenizer_source: Cran-May/tempemotacilla-miscii0218-0302
name: merge_model_2
models:
  - model: Cran-May/tempemotacilla-miscii0218-0302
    parameters:
      weight: 1.0
  - model: Cran-May/tempemotacilla-lix14Bv0.1-0308
    parameters:
      weight: 0.75
dtype: bfloat16
---
merge_method: task_arithmetic
base_model: Cran-May/tempemotacilla-sombreroopussm1-0308
tokenizer_source: Cran-May/tempemotacilla-messieropussm8-0308
name: merge_model_3
models:
  - model: Cran-May/tempemotacilla-vipercoderv1.7vsm6-0308
    parameters:
      weight: 1.0
  - model: Cran-May/tempemotacilla-sombreroopussm5-0308
    parameters:
      weight: 0.9
tokenizer_source: base
dtype: bfloat16
---
merge_method: slerp
base_model: Cran-May/tempemotacilla-messieropussm8-0308
models:
  - model: Cran-May/tempemotacilla-messieropuselite12-0308
  - model: Cran-May/tempemotacilla-messieropussm8-0308
parameters:
  t: 0.5
tokenizer_source: base
dtype: bfloat16
name: merge_model_4
---
merge_method: model_stock

base_model: Cran-May/tempemotacilla-miscii0218-0302

models:
  - model: Cran-May/tempemotacilla-miscii0218-0302
  - model: merge_model_1
  - model: merge_model_2
  - model: merge_model_3
  - model: merge_model_4
  
dtype: bfloat16

pad_to_multiple_of: 512
tokenizer_source: base

name: tempmotacilla-cinerea-0308
```

```yaml
merge_method: model_stock

base_model: Cran-May/tempemotacilla-miscii0218-0302

models:
  - model: Cran-May/tempemotacilla-miscii0218-0302
  - model: Cran-May/merge_model_20250308_1
  - model: Cran-May/merge_model_20250308_2
  - model: Cran-May/merge_model_20250308_3
  - model: Cran-May/merge_model_20250308_4
  
dtype: bfloat16

pad_to_multiple_of: 512
tokenizer_source: base

name: tempmotacilla-cinerea-0308
```
