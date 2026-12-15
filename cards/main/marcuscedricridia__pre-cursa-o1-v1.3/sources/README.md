---
base_model:
- marcuscedricridia/sbr-o1-7b
- marcuscedricridia/absolute-o1-7b
- marcuscedricridia/cursa-o1-7b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SCE](https://arxiv.org/abs/2408.07990) merge method using [marcuscedricridia/cursa-o1-7b](https://huggingface.co/marcuscedricridia/cursa-o1-7b) as a base.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/sbr-o1-7b](https://huggingface.co/marcuscedricridia/sbr-o1-7b)
* [marcuscedricridia/absolute-o1-7b](https://huggingface.co/marcuscedricridia/absolute-o1-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
model_name: "pre-cursa-o1-v1.3"
models:
  - model: marcuscedricridia/cursa-o1-7b
  - model: marcuscedricridia/sbr-o1-7b
  - model: marcuscedricridia/absolute-o1-7b
merge_method: sce
base_model: marcuscedricridia/cursa-o1-7b
parameters:
  normalize: false
  int8_mask: true
  select_topk: 1.5
dtype: bfloat16
tokenizer_source: "union"  # or "base" or a model path
chat_template: "auto"  # or a template name or Jinja2 template


```
