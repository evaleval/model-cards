---
base_model:
- jaspionjader/sof-14
- jaspionjader/sof-13
- jaspionjader/sof-10
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/sof-10](https://huggingface.co/jaspionjader/sof-10) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/sof-14](https://huggingface.co/jaspionjader/sof-14)
* [jaspionjader/sof-13](https://huggingface.co/jaspionjader/sof-13)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/sof-14
  - model: jaspionjader/sof-13
merge_method: model_stock
base_model: jaspionjader/sof-10
dtype: bfloat16

```
