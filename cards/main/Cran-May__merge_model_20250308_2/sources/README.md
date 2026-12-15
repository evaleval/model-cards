---
base_model:
- Cran-May/tempemotacilla-lix14Bv0.1-0308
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

This model was merged using the [Model Breadcrumbs with TIES](https://arxiv.org/abs/2312.06795) merge method using [Cran-May/tempemotacilla-miscii0218-0302](https://huggingface.co/Cran-May/tempemotacilla-miscii0218-0302) as a base.

### Models Merged

The following models were included in the merge:
* [Cran-May/tempemotacilla-lix14Bv0.1-0308](https://huggingface.co/Cran-May/tempemotacilla-lix14Bv0.1-0308)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: breadcrumbs_ties
base_model: Cran-May/tempemotacilla-miscii0218-0302
tokenizer_source: Cran-May/tempemotacilla-miscii0218-0302
name: merge_model_20250308_2
models:
  - model: Cran-May/tempemotacilla-miscii0218-0302
    parameters:
      weight: 1.0
  - model: Cran-May/tempemotacilla-lix14Bv0.1-0308
    parameters:
      weight: 0.75
dtype: bfloat16
```
