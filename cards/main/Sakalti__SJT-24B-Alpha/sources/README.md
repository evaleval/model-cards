---
base_model:
- Sakalti/ultiima-14B-v0.4
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the Passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Sakalti/ultiima-14B-v0.4](https://huggingface.co/Sakalti/ultiima-14B-v0.4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - layer_range: [0, 12]
    model: Sakalti/ultiima-14B-v0.4
- sources:
  - layer_range: [6, 18]
    model: Sakalti/ultiima-14B-v0.4
- sources:
  - layer_range: [12, 24]
    model: Sakalti/ultiima-14B-v0.4
- sources:
  - layer_range: [18, 32]
    model: Sakalti/ultiima-14B-v0.4
- sources:
  - layer_range: [24, 40]
    model: Sakalti/ultiima-14B-v0.4
- sources:
  - layer_range: [32, 48]
    model: Sakalti/ultiima-14B-v0.4
merge_method: passthrough
dtype: float16
```
