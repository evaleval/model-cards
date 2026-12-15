---
base_model:
- jaspionjader/bh-31
- jaspionjader/bh-30
- jaspionjader/bh-33
- jaspionjader/bh-32
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-30](https://huggingface.co/jaspionjader/bh-30) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-31](https://huggingface.co/jaspionjader/bh-31)
* [jaspionjader/bh-33](https://huggingface.co/jaspionjader/bh-33)
* [jaspionjader/bh-32](https://huggingface.co/jaspionjader/bh-32)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-31
  - model: jaspionjader/bh-32
  - model: jaspionjader/bh-33
merge_method: model_stock
base_model: jaspionjader/bh-30
dtype: bfloat16

```
