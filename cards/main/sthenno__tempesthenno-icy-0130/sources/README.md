---
base_model:
- sthenno-com/miscii-14b-1225
- sthenno/tempesthenno-nuslerp-0124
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
# tempesthenno-icy-0130

![](Azriel.webp)

Image source: [Azriel | Fandom](https://fairy-tail-fanfiction.fandom.com/es/wiki/Azriel)

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SCE](https://arxiv.org/abs/2408.07990) merge method using sthenno/tempesthenno-nuslerp-0124 as a base.

### Models Merged

The following models were included in the merge:
* sthenno/tempesthenno-icy-0130-01
* sthenno/tempesthenno-icy-0130-02
* sthenno/tempesthenno-icy-0130-03

### Configuration

The following YAML configuration was used to produce this model:

```yaml
name: tempesthenno-icy-0130
merge_method: sce
parameters:
  select_topk: 0.8
  normalize: true
dtype: float32
out_dtype: bfloat16
base_model: sthenno/tempesthenno-nuslerp-0124
tokenizer:
  source: base
chat_template: chatml
models:
  - model: sthenno/tempesthenno-icy-0130-01
  - model: sthenno/tempesthenno-icy-0130-02
  - model: sthenno/tempesthenno-icy-0130-03
```