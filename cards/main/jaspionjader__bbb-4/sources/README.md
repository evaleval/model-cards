---
base_model:
- jaspionjader/bbb-3
- jaspionjader/kstc-4-8b
- jaspionjader/kstc-5-8b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bbb-3](https://huggingface.co/jaspionjader/bbb-3) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/kstc-4-8b](https://huggingface.co/jaspionjader/kstc-4-8b)
* [jaspionjader/kstc-5-8b](https://huggingface.co/jaspionjader/kstc-5-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/kstc-4-8b
  - model: jaspionjader/bbb-3
  - model: jaspionjader/kstc-5-8b
merge_method: model_stock
base_model: jaspionjader/bbb-3
dtype: bfloat16

```
