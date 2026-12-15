---
base_model:
- jaspionjader/bh-38
- jaspionjader/bh-41
- jaspionjader/bh-39
- jaspionjader/bh-40
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-38](https://huggingface.co/jaspionjader/bh-38) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-41](https://huggingface.co/jaspionjader/bh-41)
* [jaspionjader/bh-39](https://huggingface.co/jaspionjader/bh-39)
* [jaspionjader/bh-40](https://huggingface.co/jaspionjader/bh-40)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-39
  - model: jaspionjader/bh-40
  - model: jaspionjader/bh-41
merge_method: model_stock
base_model: jaspionjader/bh-38
dtype: bfloat16

```
