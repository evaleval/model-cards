---
base_model:
- jaspionjader/slu-5
- jaspionjader/slu-2
- jaspionjader/slu-4
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/slu-2](https://huggingface.co/jaspionjader/slu-2) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/slu-5](https://huggingface.co/jaspionjader/slu-5)
* [jaspionjader/slu-4](https://huggingface.co/jaspionjader/slu-4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-5
  - model: jaspionjader/slu-4
merge_method: model_stock
base_model: jaspionjader/slu-2
dtype: bfloat16

```
