---
base_model:
- Sakalti/SJT-7B-V1.1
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
* [Sakalti/SJT-7B-V1.1](https://huggingface.co/Sakalti/SJT-7B-V1.1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - layer_range: [0, 14]
    model: Sakalti/SJT-7B-V1.1
- sources:
  - layer_range: [10, 14]
    model: Sakalti/SJT-7B-V1.1
- sources:
  - layer_range: [14, 28]
    model: Sakalti/SJT-7B-V1.1
merge_method: passthrough
dtype: float16
```
