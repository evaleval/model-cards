---
base_model:
- jaspionjader/bh-43
- jaspionjader/bh-45
- jaspionjader/bh-44
- jaspionjader/bh-42
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-42](https://huggingface.co/jaspionjader/bh-42) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-43](https://huggingface.co/jaspionjader/bh-43)
* [jaspionjader/bh-45](https://huggingface.co/jaspionjader/bh-45)
* [jaspionjader/bh-44](https://huggingface.co/jaspionjader/bh-44)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-43
  - model: jaspionjader/bh-44
  - model: jaspionjader/bh-45
merge_method: model_stock
base_model: jaspionjader/bh-42
dtype: bfloat16

```
