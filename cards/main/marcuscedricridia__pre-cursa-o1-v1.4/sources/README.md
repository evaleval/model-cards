---
base_model:
- marcuscedricridia/cursa-o1-7b
- marcuscedricridia/sbr-o1-7b
- marcuscedricridia/absolute-o1-7b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [DELLA](https://arxiv.org/abs/2406.11617) merge method using [marcuscedricridia/cursa-o1-7b](https://huggingface.co/marcuscedricridia/cursa-o1-7b) as a base.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/sbr-o1-7b](https://huggingface.co/marcuscedricridia/sbr-o1-7b)
* [marcuscedricridia/absolute-o1-7b](https://huggingface.co/marcuscedricridia/absolute-o1-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
model_name: "pre-cursa-o1-v1.4"
models:
  - model: marcuscedricridia/cursa-o1-7b
  - model: marcuscedricridia/sbr-o1-7b
    parameters:
      weight: 0.5 
      density: 0.66
      lambda: 1.00
  - model: marcuscedricridia/absolute-o1-7b
    parameters:
      weight: 0.5 
      density: 0.66
      lambda: 1.00
merge_method: della
base_model: marcuscedricridia/cursa-o1-7b
parameters:
  weight: 1 
  density: 1
  lambda: 1.1
  gamma: 0.85
  epsilon: 0.03
  int8_mask: true
dtype: bfloat16
tokenizer_source: "union"  # or "base" or a model path
chat_template: "auto"  # or a template name or Jinja2 template

```
