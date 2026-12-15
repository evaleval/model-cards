---
base_model:
- sthenno/tempesthenno-ppo-ckpt40
- sthenno/tempesthenno-nuslerp-0124
- sthenno/tempesthenno-kto-0205-ckpt80
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [sthenno/tempesthenno-nuslerp-0124](https://huggingface.co/sthenno/tempesthenno-nuslerp-0124) as a base.

### Models Merged

The following models were included in the merge:
* [sthenno/tempesthenno-ppo-ckpt40](https://huggingface.co/sthenno/tempesthenno-ppo-ckpt40)
* [sthenno/tempesthenno-kto-0205-ckpt80](https://huggingface.co/sthenno/tempesthenno-kto-0205-ckpt80)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
name:                Miisce-one
merge_method:        model_stock
base_model:          sthenno/tempesthenno-nuslerp-0124
tokenizer:
  source: "base"
dtype:               float32
out_dtype:           bfloat16
models:
  - model:           sthenno/tempesthenno-kto-0205-ckpt80
  - model:           sthenno/tempesthenno-ppo-ckpt40

```
