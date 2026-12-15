---
base_model:
- marcuscedricridia/Hush-Qwen2.5-7B-della3
- marcuscedricridia/Hush-Qwen2.5-7B-della2
- marcuscedricridia/Hush-Qwen2.5-7B-della1
- marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.3-1M
- marcuscedricridia/Hush-Qwen2.5-7B-della4
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.3-1M](https://huggingface.co/marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.3-1M) as a base.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/Hush-Qwen2.5-7B-della3](https://huggingface.co/marcuscedricridia/Hush-Qwen2.5-7B-della3)
* [marcuscedricridia/Hush-Qwen2.5-7B-della2](https://huggingface.co/marcuscedricridia/Hush-Qwen2.5-7B-della2)
* [marcuscedricridia/Hush-Qwen2.5-7B-della1](https://huggingface.co/marcuscedricridia/Hush-Qwen2.5-7B-della1)
* [marcuscedricridia/Hush-Qwen2.5-7B-della4](https://huggingface.co/marcuscedricridia/Hush-Qwen2.5-7B-della4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock  
base_model: marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.3-1M
models:  
  - model: marcuscedricridia/Hush-Qwen2.5-7B-della1
  - model: marcuscedricridia/Hush-Qwen2.5-7B-della2 
  - model: marcuscedricridia/Hush-Qwen2.5-7B-della3  
  - model: marcuscedricridia/Hush-Qwen2.5-7B-della4 
dtype: bfloat16  
tokenizer_source: base  
int8_mask: true  
normalize: true  
name: Hush-Qwen2.5-7B-v1.3

```
