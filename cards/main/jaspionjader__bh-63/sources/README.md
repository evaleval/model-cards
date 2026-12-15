---
base_model:
- mergekit-community/aka-test
- jaspionjader/bh-62
- jaspionjader/bh-61
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-62](https://huggingface.co/jaspionjader/bh-62) as a base.

### Models Merged

The following models were included in the merge:
* [mergekit-community/aka-test](https://huggingface.co/mergekit-community/aka-test)
* [jaspionjader/bh-61](https://huggingface.co/jaspionjader/bh-61)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: mergekit-community/aka-test
  - model: jaspionjader/bh-61
merge_method: model_stock
base_model: jaspionjader/bh-62
dtype: bfloat16

```
