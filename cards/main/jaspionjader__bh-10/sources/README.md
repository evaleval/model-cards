---
base_model:
- jaspionjader/bh-7
- jaspionjader/bh-8
- jaspionjader/bh-9
- jaspionjader/bh-6
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-6](https://huggingface.co/jaspionjader/bh-6) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-7](https://huggingface.co/jaspionjader/bh-7)
* [jaspionjader/bh-8](https://huggingface.co/jaspionjader/bh-8)
* [jaspionjader/bh-9](https://huggingface.co/jaspionjader/bh-9)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-7
  - model: jaspionjader/bh-8
  - model: jaspionjader/bh-9
merge_method: model_stock
base_model: jaspionjader/bh-6
dtype: bfloat16

```
