---
base_model:
- jaspionjader/slu-17
- jaspionjader/slu-16
- jaspionjader/slu-19
- jaspionjader/slu-18
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/slu-17](https://huggingface.co/jaspionjader/slu-17) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/slu-16](https://huggingface.co/jaspionjader/slu-16)
* [jaspionjader/slu-19](https://huggingface.co/jaspionjader/slu-19)
* [jaspionjader/slu-18](https://huggingface.co/jaspionjader/slu-18)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-16
  - model: jaspionjader/slu-18
  - model: jaspionjader/slu-19
merge_method: model_stock
base_model: jaspionjader/slu-17
dtype: bfloat16

```
