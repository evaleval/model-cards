---
base_model:
- jaspionjader/kstc-1-8b
- jaspionjader/Kosmos-EVAA-Franken-v37-8B
- jaspionjader/Kosmos-EVAA-Franken-v38-8B
- jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B
- jaspionjader/kstc-2-8b
- jaspionjader/kstc-3-8b
- jaspionjader/Kosmos-EVAA-Franken-Immersive-v41-8B
- jaspionjader/Kosmos-EVAA-Franken-Immersive-v40-8B
- jaspionjader/kstc-4-8b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/kstc-4-8b](https://huggingface.co/jaspionjader/kstc-4-8b) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/kstc-1-8b](https://huggingface.co/jaspionjader/kstc-1-8b)
* [jaspionjader/Kosmos-EVAA-Franken-v37-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-v37-8B)
* [jaspionjader/Kosmos-EVAA-Franken-v38-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-v38-8B)
* [jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B)
* [jaspionjader/kstc-2-8b](https://huggingface.co/jaspionjader/kstc-2-8b)
* [jaspionjader/kstc-3-8b](https://huggingface.co/jaspionjader/kstc-3-8b)
* [jaspionjader/Kosmos-EVAA-Franken-Immersive-v41-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-Immersive-v41-8B)
* [jaspionjader/Kosmos-EVAA-Franken-Immersive-v40-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-Immersive-v40-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/kstc-4-8b
  - model: jaspionjader/kstc-1-8b
  - model: jaspionjader/kstc-2-8b
  - model: jaspionjader/kstc-3-8b
  - model: jaspionjader/Kosmos-EVAA-Franken-Immersive-v41-8B
  - model: jaspionjader/Kosmos-EVAA-Franken-Immersive-v40-8B
  - model: jaspionjader/Kosmos-EVAA-Franken-Immersive-v39-8B
  - model: jaspionjader/Kosmos-EVAA-Franken-v38-8B
  - model: jaspionjader/Kosmos-EVAA-Franken-v37-8B
merge_method: model_stock
base_model: jaspionjader/kstc-4-8b
dtype: bfloat16

```
