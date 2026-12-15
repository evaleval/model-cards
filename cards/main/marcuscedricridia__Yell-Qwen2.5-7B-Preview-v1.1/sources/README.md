---
base_model:
- marcuscedricridia/Yell-Qwen2.5-7B-1M-della4
- marcuscedricridia/Yell-Qwen2.5-7B-Stock
- marcuscedricridia/Yell-Qwen2.5-7B-1M-della2
- marcuscedricridia/Yell-Qwen2.5-7B-1M-della3-extra
- marcuscedricridia/Yell-Qwen2.5-7B-1M-della1
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [marcuscedricridia/Yell-Qwen2.5-7B-1M-della1](https://huggingface.co/marcuscedricridia/Yell-Qwen2.5-7B-1M-della1) as a base.

### Models Merged

The following models were included in the merge:
* [marcuscedricridia/Yell-Qwen2.5-7B-1M-della4](https://huggingface.co/marcuscedricridia/Yell-Qwen2.5-7B-1M-della4)
* [marcuscedricridia/Yell-Qwen2.5-7B-Stock](https://huggingface.co/marcuscedricridia/Yell-Qwen2.5-7B-Stock)
* [marcuscedricridia/Yell-Qwen2.5-7B-1M-della2](https://huggingface.co/marcuscedricridia/Yell-Qwen2.5-7B-1M-della2)
* [marcuscedricridia/Yell-Qwen2.5-7B-1M-della3-extra](https://huggingface.co/marcuscedricridia/Yell-Qwen2.5-7B-1M-della3-extra)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock  
base_model: marcuscedricridia/Yell-Qwen2.5-7B-1M-della1
models:  
  - model: marcuscedricridia/Yell-Qwen2.5-7B-1M-della2
  - model: marcuscedricridia/Yell-Qwen2.5-7B-1M-della3-extra
  - model: marcuscedricridia/Yell-Qwen2.5-7B-1M-della4
  - model: marcuscedricridia/Yell-Qwen2.5-7B-Stock  
dtype: bfloat16  
tokenizer_source: base  
int8_mask: true  
normalize: true  
name: Yell-Qwen2.5-7B-Preview-v1.1

```
