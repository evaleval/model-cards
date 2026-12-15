---
base_model:
- huihui-ai/DeepSeek-R1-Distill-Qwen-7B-abliterated-v2
- marcuscedricridia/cursa-o1-7b
- suayptalha/Clarus-7B-v0.2
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Linear DARE](https://arxiv.org/abs/2311.03099) merge method using [marcuscedricridia/cursa-o1-7b](https://huggingface.co/marcuscedricridia/cursa-o1-7b) as a base.

### Models Merged

The following models were included in the merge:
* [huihui-ai/DeepSeek-R1-Distill-Qwen-7B-abliterated-v2](https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-7B-abliterated-v2)
* [suayptalha/Clarus-7B-v0.2](https://huggingface.co/suayptalha/Clarus-7B-v0.2)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
model_name: "r1o-et"
models:
  - model: marcuscedricridia/cursa-o1-7b
    #no parameters necessary for base model
  - model: huihui-ai/DeepSeek-R1-Distill-Qwen-7B-abliterated-v2
    parameters:
      density: 0.5
      weight: 0.5
  - model: suayptalha/Clarus-7B-v0.2
    parameters:
      density: 0.5
      weight: 0.5

merge_method: dare_linear
base_model: marcuscedricridia/cursa-o1-7b
parameters:
  normalize: false
  int8_mask: true
dtype: bfloat16
tokenizer_source: "union"  # or "base" or a model path
chat_template: "auto"  # or a template name or Jinja2 template

```
