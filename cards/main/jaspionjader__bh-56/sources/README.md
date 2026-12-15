---
base_model:
- jaspionjader/bh-48
- jaspionjader/slu-37
- jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
- jaspionjader/bh-47
- jaspionjader/bh-55
- jaspionjader/bh-49
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/bh-55](https://huggingface.co/jaspionjader/bh-55) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/bh-48](https://huggingface.co/jaspionjader/bh-48)
* [jaspionjader/slu-37](https://huggingface.co/jaspionjader/slu-37)
* [jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B)
* [jaspionjader/bh-47](https://huggingface.co/jaspionjader/bh-47)
* [jaspionjader/bh-49](https://huggingface.co/jaspionjader/bh-49)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/bh-47
  - model: jaspionjader/bh-48
  - model: jaspionjader/bh-49
  - model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
  - model: jaspionjader/slu-37
merge_method: model_stock
base_model: jaspionjader/bh-55
dtype: bfloat16

```
