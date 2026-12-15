---
base_model: []
library_name: transformers
tags:
- mergekit
- merge

---
# Ice0.74

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method using F:\FModels\Ice0.73-01.02-RP + E:\FModels\Ice0.40-lora as a base.

### Models Merged

The following models were included in the merge:


### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: F:\FModels\Ice0.73-01.02-RP+E:\FModels\Ice0.40-lora
dtype: bfloat16
merge_method: passthrough
models:
  - model: F:\FModels\Ice0.73-01.02-RP+E:\FModels\Ice0.40-lora
```
