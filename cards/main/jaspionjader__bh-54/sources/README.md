---
base_model:
- jaspionjader/bh-53
- jaspionjader/bh-51
- jaspionjader/bh-50
- jaspionjader/bh-52
- jaspionjader/bh-48
- jaspionjader/bh-26
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-26](https://huggingface.co/jaspionjader/bh-26) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-53](https://huggingface.co/jaspionjader/bh-53)
* [jaspionjader/bh-51](https://huggingface.co/jaspionjader/bh-51)
* [jaspionjader/bh-50](https://huggingface.co/jaspionjader/bh-50)
* [jaspionjader/bh-52](https://huggingface.co/jaspionjader/bh-52)
* [jaspionjader/bh-48](https://huggingface.co/jaspionjader/bh-48)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-48
  - model: jaspionjader/bh-50
  - model: jaspionjader/bh-51
  - model: jaspionjader/bh-52
  - model: jaspionjader/bh-53
merge_method: model_stock
base_model: jaspionjader/bh-26
dtype: bfloat16

```
