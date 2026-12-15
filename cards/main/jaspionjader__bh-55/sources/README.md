---
base_model:
- jaspionjader/bh-54
- jaspionjader/bh-48
- jaspionjader/bh-50
- jaspionjader/fr-18-8b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/fr-18-8b](https://huggingface.co/jaspionjader/fr-18-8b) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-54](https://huggingface.co/jaspionjader/bh-54)
* [jaspionjader/bh-48](https://huggingface.co/jaspionjader/bh-48)
* [jaspionjader/bh-50](https://huggingface.co/jaspionjader/bh-50)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-48
  - model: jaspionjader/bh-50
  - model: jaspionjader/bh-54
merge_method: model_stock
base_model: jaspionjader/fr-18-8b
dtype: bfloat16

```
