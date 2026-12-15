---
base_model:
- nbeerbower/mistral-nemo-kartoffel-12B
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# BigKartoffel-mistral-nemo

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

Inspired by [mlabonne/BigQwen2.5-52B-Instruct](mlabonne/BigQwen2.5-52B-Instruct) and [mlabonne/Meta-Llama-3-120B-Instruct](https://huggingface.co/mlabonne/Meta-Llama-3-120B-Instruct).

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
  - layer_range: [0, 10]
    model: nbeerbower/mistral-nemo-kartoffel-12B
- sources:
  - layer_range: [5, 15]
    model: nbeerbower/mistral-nemo-kartoffel-12B
- sources:
  - layer_range: [10, 20]
    model: nbeerbower/mistral-nemo-kartoffel-12B
- sources:
  - layer_range: [15, 25]
    model: nbeerbower/mistral-nemo-kartoffel-12B
- sources:
  - layer_range: [20, 30]
    model: nbeerbower/mistral-nemo-kartoffel-12B
- sources:
  - layer_range: [25, 35]
    model: nbeerbower/mistral-nemo-kartoffel-12B
- sources:
  - layer_range: [30, 40]
    model: nbeerbower/mistral-nemo-kartoffel-12B
merge_method: passthrough
dtype: float16

```