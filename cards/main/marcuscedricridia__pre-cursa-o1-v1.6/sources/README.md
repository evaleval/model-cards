---
base_model:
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

This model was merged using the [Linear](https://arxiv.org/abs/2203.05482) merge method.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/absolute-o1-7b](https://huggingface.co/marcuscedricridia/absolute-o1-7b)
* [marcuscedricridia/cursa-o1-7b](https://huggingface.co/marcuscedricridia/cursa-o1-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
model_name: "pre-cursa-o1-v1.6"
models:
  - model: marcuscedricridia/cursa-o1-7b
    parameters:
      weight: 1.0
  - model: marcuscedricridia/absolute-o1-7b
    parameters:
      weight: 1.0
  - model: marcuscedricridia/cursa-o1-7b
    parameters:
      weight: 1.0
merge_method: linear
normalize: false
int8_mask: true
dtype: bfloat16
tokenizer_source: "union"  # or "base" or a model path
chat_template: "auto"  # or a template name or Jinja2 template



```
