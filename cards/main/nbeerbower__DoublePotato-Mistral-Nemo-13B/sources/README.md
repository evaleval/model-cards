---
base_model:
- nbeerbower/mistral-nemo-kartoffel-12B
library_name: transformers
tags:
- mergekit
- merge

---
# DoppelPotato

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the Passthrough merge method.

### Models Merged

The following models were included in the merge:
* [nbeerbower/mistral-nemo-kartoffel-12B](https://huggingface.co/nbeerbower/mistral-nemo-kartoffel-12B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: nbeerbower/mistral-nemo-kartoffel-12B
        layer_range: [0, 26]
  - sources:
      - model: nbeerbower/mistral-nemo-kartoffel-12B
        layer_range: [27, 33]
  - sources:
      - model: nbeerbower/mistral-nemo-kartoffel-12B
        layer_range: [27, 33]
  - sources:
      - model: nbeerbower/mistral-nemo-kartoffel-12B
        layer_range: [34, 40]
            
merge_method: passthrough
dtype: bfloat16


```
