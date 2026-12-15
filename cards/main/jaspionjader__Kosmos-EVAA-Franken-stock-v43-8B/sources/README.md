---
base_model:
- jaspionjader/ek-6
- jaspionjader/ek-5
- jaspionjader/ek-3
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/ek-3](https://huggingface.co/jaspionjader/ek-3) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/ek-6](https://huggingface.co/jaspionjader/ek-6)
* [jaspionjader/ek-5](https://huggingface.co/jaspionjader/ek-5)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/ek-5
  - model: jaspionjader/ek-6
merge_method: model_stock
base_model: jaspionjader/ek-3
dtype: bfloat16
```
