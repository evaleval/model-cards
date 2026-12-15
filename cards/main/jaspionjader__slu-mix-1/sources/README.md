---
base_model:
- jaspionjader/Kosmos-EVAA-PRP-v33-8B
- jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
- jaspionjader/slu-33
- jaspionjader/Kosmos-EVAA-Franken-v37-8B
- jaspionjader/slu-32
- jaspionjader/f-8-8b
- jaspionjader/kstc-5-8b
- jaspionjader/f-5-8b
- jaspionjader/Kosmos-EVAA-mix-v35-8B
- jaspionjader/f-2-8b
- jaspionjader/slu-29
- jaspionjader/Kosmos-EVAA-Franken-v36-8B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/slu-29](https://huggingface.co/jaspionjader/slu-29) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/Kosmos-EVAA-PRP-v33-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-PRP-v33-8B)
* [jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B)
* [jaspionjader/slu-33](https://huggingface.co/jaspionjader/slu-33)
* [jaspionjader/Kosmos-EVAA-Franken-v37-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-v37-8B)
* [jaspionjader/slu-32](https://huggingface.co/jaspionjader/slu-32)
* [jaspionjader/f-8-8b](https://huggingface.co/jaspionjader/f-8-8b)
* [jaspionjader/kstc-5-8b](https://huggingface.co/jaspionjader/kstc-5-8b)
* [jaspionjader/f-5-8b](https://huggingface.co/jaspionjader/f-5-8b)
* [jaspionjader/Kosmos-EVAA-mix-v35-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-mix-v35-8B)
* [jaspionjader/f-2-8b](https://huggingface.co/jaspionjader/f-2-8b)
* [jaspionjader/Kosmos-EVAA-Franken-v36-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-v36-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/slu-32
  - model: jaspionjader/slu-33
  - model: jaspionjader/Kosmos-EVAA-immersive-sof-v44-8B
  - model: jaspionjader/Kosmos-EVAA-mix-v35-8B
  - model: jaspionjader/f-5-8b
  - model: jaspionjader/Kosmos-EVAA-PRP-v33-8B
  - model: jaspionjader/f-2-8b
  - model: jaspionjader/Kosmos-EVAA-Franken-v36-8B
  - model: jaspionjader/Kosmos-EVAA-Franken-v37-8B
  - model: jaspionjader/f-8-8b
  - model: jaspionjader/kstc-5-8b
merge_method: model_stock
base_model: jaspionjader/slu-29
dtype: bfloat16

```
