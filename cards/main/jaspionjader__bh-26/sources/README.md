---
base_model:
- jaspionjader/bh-25
- jaspionjader/bh-24
- jaspionjader/bh-23
- jaspionjader/bh-22
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-22](https://huggingface.co/jaspionjader/bh-22) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-25](https://huggingface.co/jaspionjader/bh-25)
* [jaspionjader/bh-24](https://huggingface.co/jaspionjader/bh-24)
* [jaspionjader/bh-23](https://huggingface.co/jaspionjader/bh-23)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-23
  - model: jaspionjader/bh-24
  - model: jaspionjader/bh-25
merge_method: model_stock
base_model: jaspionjader/bh-22
dtype: bfloat16

```
