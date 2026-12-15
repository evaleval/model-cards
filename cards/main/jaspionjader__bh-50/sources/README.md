---
base_model:
- jaspionjader/bh-46
- jaspionjader/bh-49
- jaspionjader/bh-48
- jaspionjader/bh-47
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-46](https://huggingface.co/jaspionjader/bh-46) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-49](https://huggingface.co/jaspionjader/bh-49)
* [jaspionjader/bh-48](https://huggingface.co/jaspionjader/bh-48)
* [jaspionjader/bh-47](https://huggingface.co/jaspionjader/bh-47)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-47
  - model: jaspionjader/bh-48
  - model: jaspionjader/bh-49
merge_method: model_stock
base_model: jaspionjader/bh-46
dtype: bfloat16

```
