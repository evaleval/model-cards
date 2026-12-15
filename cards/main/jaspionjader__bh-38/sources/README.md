---
base_model:
- jaspionjader/bh-37
- jaspionjader/bh-34
- jaspionjader/bh-36
- jaspionjader/bh-35
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-34](https://huggingface.co/jaspionjader/bh-34) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-37](https://huggingface.co/jaspionjader/bh-37)
* [jaspionjader/bh-36](https://huggingface.co/jaspionjader/bh-36)
* [jaspionjader/bh-35](https://huggingface.co/jaspionjader/bh-35)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-35
  - model: jaspionjader/bh-36
  - model: jaspionjader/bh-37
merge_method: model_stock
base_model: jaspionjader/bh-34
dtype: bfloat16

```
