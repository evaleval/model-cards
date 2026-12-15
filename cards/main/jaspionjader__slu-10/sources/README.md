---
base_model:
- jaspionjader/slu-3
- jaspionjader/slu-6
- jaspionjader/slu-2
- jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
- jaspionjader/slu-8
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
* [jaspionjader/slu-3](https://huggingface.co/jaspionjader/slu-3)
* [jaspionjader/slu-6](https://huggingface.co/jaspionjader/slu-6)
* [jaspionjader/slu-2](https://huggingface.co/jaspionjader/slu-2)
* [jaspionjader/slu-8](https://huggingface.co/jaspionjader/slu-8)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-2
  - model: jaspionjader/slu-6
  - model: jaspionjader/slu-3
  - model: jaspionjader/slu-8
merge_method: model_stock
base_model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
dtype: bfloat16

```
