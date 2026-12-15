---
base_model:
- Sakalti/SJT-0.5B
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
* [Sakalti/SJT-0.5B](https://huggingface.co/Sakalti/SJT-0.5B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [0, 12]
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [6, 18]
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [12, 24]
    - model: Sakalti/SJT-0.5B
      layer_range: [0, 12]
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [6, 18]
  - sources:
    - model: Sakalti/SJT-0.5B
      layer_range: [12, 24]
merge_method: passthrough
dtype: float16
```
