---
base_model: [Meta-Llama-3-8B-Instruct]
library_name: transformers
language:
  - en
pipeline_tag: text-generation
tags:
  - pytorch
  - llama
  - llama-3
  - mergekit
  - merge
license: llama3
---
# 13B

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct

### Configuration

The following YAML configuration was used to produce this model:

```yaml
dtype: bfloat16
merge_method: passthrough
slices:
- sources:
  - layer_range: [0, 8]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct
- sources:
  - layer_range: [4, 12]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct
- sources:
  - layer_range: [8, 16]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct
- sources:
  - layer_range: [12, 20]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct
- sources:
  - layer_range: [16, 24]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct
- sources:
  - layer_range: [20, 28]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct
- sources:
  - layer_range: [24, 32]
    model: F:\text-generation-webui\models\meta-llama_Meta-Llama-3-8B-Instruct


```
