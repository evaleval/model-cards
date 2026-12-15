---
base_model:
- jaspionjader/slu-23
- jaspionjader/slu-25
- jaspionjader/slu-31
- jaspionjader/slu-29
- jaspionjader/sof-10
- jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/slu-23](https://huggingface.co/jaspionjader/slu-23)
* [jaspionjader/slu-25](https://huggingface.co/jaspionjader/slu-25)
* [jaspionjader/slu-31](https://huggingface.co/jaspionjader/slu-31)
* [jaspionjader/slu-29](https://huggingface.co/jaspionjader/slu-29)
* [jaspionjader/sof-10](https://huggingface.co/jaspionjader/sof-10)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-31
  - model: jaspionjader/slu-29
  - model: jaspionjader/slu-25
  - model: jaspionjader/slu-23
  - model: jaspionjader/sof-10
merge_method: model_stock
base_model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
dtype: bfloat16

```
