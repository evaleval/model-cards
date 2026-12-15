---
base_model:
- jaspionjader/bh-21
- jaspionjader/bh-20
- jaspionjader/bh-18
- jaspionjader/bh-19
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-18](https://huggingface.co/jaspionjader/bh-18) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-21](https://huggingface.co/jaspionjader/bh-21)
* [jaspionjader/bh-20](https://huggingface.co/jaspionjader/bh-20)
* [jaspionjader/bh-19](https://huggingface.co/jaspionjader/bh-19)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-19
  - model: jaspionjader/bh-20
  - model: jaspionjader/bh-21
merge_method: model_stock
base_model: jaspionjader/bh-18
dtype: bfloat16

```
