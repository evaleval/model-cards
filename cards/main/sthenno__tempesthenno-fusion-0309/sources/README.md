---
base_model:
- sthenno-com/miscii-14b-0218
- sthenno/tempesthenno-sft-0309-ckpt10
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
language:
- en
- zh
metrics:
- accuracy
---
# fs-01

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Arcee Fusion](https://arcee.ai) merge method using [sthenno-com/miscii-14b-0218](https://huggingface.co/sthenno-com/miscii-14b-0218) as a base.

### Models Merged

The following models were included in the merge:
* /home/ubuntu/tmp/models/tempesthenno-sft-0309-stage1-ckpt10

### Configuration

The following YAML configuration was used to produce this model:

```yaml
name: fs-01
merge_method: arcee_fusion
base_model: sthenno-com/miscii-14b-0218
tokenizer:
  source: base
dtype: bfloat16
parameters:
  normalize: true
  rescale: false
models:
  - model: /home/ubuntu/tmp/models/tempesthenno-sft-0309-stage1-ckpt10

```