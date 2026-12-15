---
base_model:
- jaspionjader/bh-60
- jaspionjader/bh-61
- jaspionjader/Kosmos-EVAA-immersive-mix-v45.1-8B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/Kosmos-EVAA-immersive-mix-v45.1-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-immersive-mix-v45.1-8B) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-60](https://huggingface.co/jaspionjader/bh-60)
* [jaspionjader/bh-61](https://huggingface.co/jaspionjader/bh-61)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-60
  - model: jaspionjader/bh-61
merge_method: model_stock
base_model: jaspionjader/Kosmos-EVAA-immersive-mix-v45.1-8B
dtype: bfloat16

```
