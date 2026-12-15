---
base_model:
- jaspionjader/slu-23
- jaspionjader/slu-25
- jaspionjader/slu-32
- jaspionjader/slu-29
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/slu-29](https://huggingface.co/jaspionjader/slu-29) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/slu-23](https://huggingface.co/jaspionjader/slu-23)
* [jaspionjader/slu-25](https://huggingface.co/jaspionjader/slu-25)
* [jaspionjader/slu-32](https://huggingface.co/jaspionjader/slu-32)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-32
  - model: jaspionjader/slu-25
  - model: jaspionjader/slu-23
merge_method: model_stock
base_model: jaspionjader/slu-29
dtype: bfloat16

```
