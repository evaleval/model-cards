---
base_model:
- jaspionjader/kstc-5-8b
- jaspionjader/bbb-1
- jaspionjader/kstc-4-8b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/kstc-5-8b](https://huggingface.co/jaspionjader/kstc-5-8b) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bbb-1](https://huggingface.co/jaspionjader/bbb-1)
* [jaspionjader/kstc-4-8b](https://huggingface.co/jaspionjader/kstc-4-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/kstc-4-8b
  - model: jaspionjader/kstc-5-8b
  - model: jaspionjader/bbb-1
merge_method: model_stock
base_model: jaspionjader/kstc-5-8b
dtype: bfloat16

```
