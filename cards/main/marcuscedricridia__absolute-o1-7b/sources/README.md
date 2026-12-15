---
base_model:
- marcuscedricridia/olmner-della-7b
- Xiaojian9992024/Qwen2.5-THREADRIPPER-Small
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/olmner-della-7b](https://huggingface.co/marcuscedricridia/olmner-della-7b)
* [Xiaojian9992024/Qwen2.5-THREADRIPPER-Small](https://huggingface.co/Xiaojian9992024/Qwen2.5-THREADRIPPER-Small)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
model_name: "olmner-o1-7b"
base_model: Xiaojian9992024/Qwen2.5-THREADRIPPER-Small
merge_method: slerp
dtype: bfloat16
tokenizer_source: "union"  # or "base" or a model path
chat_template: "auto"  # or a template name or Jinja2 template
slices:
  - sources:
      - model: Xiaojian9992024/Qwen2.5-THREADRIPPER-Small
        layer_range: [0, 28]
      - model: marcuscedricridia/olmner-della-7b
        layer_range: [0, 28]
parameters:
  t:
    - filter: self_attn
      value: [0.0, 0.3, 0.5, 0.7, 1.0]
    - filter: mlp
      value: [1.0, 0.7, 0.5, 0.3, 0.0]
    - filter: input_layernorm|post_attention_layernorm
      value: 0.5
    - value: 0.5

```
