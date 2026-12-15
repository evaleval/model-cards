---
base_model:
- jaspionjader/bh-15
- jaspionjader/bh-16
- jaspionjader/bh-17
- jaspionjader/bh-14
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-14](https://huggingface.co/jaspionjader/bh-14) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-15](https://huggingface.co/jaspionjader/bh-15)
* [jaspionjader/bh-16](https://huggingface.co/jaspionjader/bh-16)
* [jaspionjader/bh-17](https://huggingface.co/jaspionjader/bh-17)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-15
  - model: jaspionjader/bh-16
  - model: jaspionjader/bh-17
merge_method: model_stock
base_model: jaspionjader/bh-14
dtype: bfloat16

```
