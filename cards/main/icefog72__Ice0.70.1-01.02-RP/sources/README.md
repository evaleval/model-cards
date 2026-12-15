---
base_model: []
library_name: transformers
tags:
- mergekit
- merge

---
# Ice0.70.1

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method using H:\FModels\bagel-dpo-7b-v0.5 + D:\FModels\Ice0.70-25.01-RP-lora as a base.

### Models Merged

The following models were included in the merge:


### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: H:\FModels\bagel-dpo-7b-v0.5+D:\FModels\Ice0.70-25.01-RP-lora
dtype: bfloat16
merge_method: passthrough
models:
  - model: H:\FModels\bagel-dpo-7b-v0.5+D:\FModels\Ice0.70-25.01-RP-lora
```
