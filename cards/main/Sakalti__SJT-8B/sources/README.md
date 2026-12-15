---
base_model:
- Sakalti/model-3
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Sakalti/model-3](https://huggingface.co/Sakalti/model-3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - layer_range: [0, 14]
    model: Sakalti/model-3
- sources:
  - layer_range: [10, 14]
    model: Sakalti/model-3
- sources:
  - layer_range: [14, 28]
    model: Sakalti/model-3
merge_method: passthrough
dtype: float16

```
