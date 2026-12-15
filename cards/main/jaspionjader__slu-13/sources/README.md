---
base_model:
- jaspionjader/slu-11
- jaspionjader/slu-10
- jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
- jaspionjader/slu-12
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
* [jaspionjader/slu-11](https://huggingface.co/jaspionjader/slu-11)
* [jaspionjader/slu-10](https://huggingface.co/jaspionjader/slu-10)
* [jaspionjader/slu-12](https://huggingface.co/jaspionjader/slu-12)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-11
  - model: jaspionjader/slu-12
  - model: jaspionjader/slu-10
merge_method: model_stock
base_model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
dtype: bfloat16

```
