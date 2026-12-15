---
base_model:
- marcuscedricridia/Qwen2.5-7B-1M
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

This model was merged using the [DELLA](https://arxiv.org/abs/2406.11617) merge method using [marcuscedricridia/Qwen2.5-7B-1M](https://huggingface.co/marcuscedricridia/Qwen2.5-7B-1M) as a base.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/sbr-o1-7b](https://huggingface.co/marcuscedricridia/sbr-o1-7b)
* [marcuscedricridia/absolute-o1-7b](https://huggingface.co/marcuscedricridia/absolute-o1-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:  
  - model: marcuscedricridia/absolute-o1-7b
    parameters:  
      density: 1  
      weight: 1  
      lambda: 0.9
  - model: marcuscedricridia/sbr-o1-7b
    parameters:  
      density: 1  
      weight: 1  
      lambda: 0.9  
merge_method: della  
base_model: marcuscedricridia/Qwen2.5-7B-1M
parameters:  
  density: 1  
  weight: 1  
  lambda: 0.9  
  normalize: true  
  int8_mask: true  
dtype: bfloat16  
tokenizer_source: base  
name: Qwen2.5-7B-Preview

```
