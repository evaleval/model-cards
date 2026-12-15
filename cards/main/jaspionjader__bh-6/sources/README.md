---
base_model:
- jaspionjader/bh-3
- jaspionjader/bh-5
- jaspionjader/bh-4
- jaspionjader/bh-2
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-2](https://huggingface.co/jaspionjader/bh-2) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-3](https://huggingface.co/jaspionjader/bh-3)
* [jaspionjader/bh-5](https://huggingface.co/jaspionjader/bh-5)
* [jaspionjader/bh-4](https://huggingface.co/jaspionjader/bh-4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-3
  - model: jaspionjader/bh-4
  - model: jaspionjader/bh-5
merge_method: model_stock
base_model: jaspionjader/bh-2
dtype: bfloat16

```
