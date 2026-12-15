---
base_model:
- jaspionjader/sof-5
- jaspionjader/Kosmos-EVAA-Franken-stock-v43-8B
- jaspionjader/ek-6
- jaspionjader/sof-3
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [jaspionjader/Kosmos-EVAA-Franken-stock-v43-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-Franken-stock-v43-8B) as a base.

### Models Merged

The following models were included in the merge:
* [jaspionjader/sof-5](https://huggingface.co/jaspionjader/sof-5)
* [jaspionjader/ek-6](https://huggingface.co/jaspionjader/ek-6)
* [jaspionjader/sof-3](https://huggingface.co/jaspionjader/sof-3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: jaspionjader/sof-5
  - model: jaspionjader/sof-3
  - model: jaspionjader/ek-6
merge_method: model_stock
base_model: jaspionjader/Kosmos-EVAA-Franken-stock-v43-8B
dtype: bfloat16

```
