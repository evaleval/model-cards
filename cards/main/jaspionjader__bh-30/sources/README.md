---
base_model:
- jaspionjader/bh-28
- jaspionjader/bh-26
- jaspionjader/bh-29
- jaspionjader/bh-27
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-26](https://huggingface.co/jaspionjader/bh-26) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-28](https://huggingface.co/jaspionjader/bh-28)
* [jaspionjader/bh-29](https://huggingface.co/jaspionjader/bh-29)
* [jaspionjader/bh-27](https://huggingface.co/jaspionjader/bh-27)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-27
  - model: jaspionjader/bh-28
  - model: jaspionjader/bh-29
merge_method: model_stock
base_model: jaspionjader/bh-26
dtype: bfloat16

```
