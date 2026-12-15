---
base_model:
- sthenno-com/miscii-14b-0218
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
# ms-07

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [sthenno-com/miscii-14b-0218](https://huggingface.co/sthenno-com/miscii-14b-0218) as a base.

### Models Merged

The following models were included in the merge:
* /home/ubuntu/tmp/models/fs-01
* /home/ubuntu/tmp/models/tempesthenno-sft-0309-stage1-ckpt10
* /home/ubuntu/tmp/models/tempesthenno-sft-0309-stage1-ckpt5

### Configuration

The following YAML configuration was used to produce this model:

```yaml
name: ms-07
merge_method: model_stock
base_model: sthenno-com/miscii-14b-0218
tokenizer:
  source: base
dtype: bfloat16
parameters:
  normalize: true
  rescale: false
models:
  - model: /home/ubuntu/tmp/models/fs-01
  - model: /home/ubuntu/tmp/models/tempesthenno-sft-0309-stage1-ckpt5
  - model: /home/ubuntu/tmp/models/tempesthenno-sft-0309-stage1-ckpt10

```