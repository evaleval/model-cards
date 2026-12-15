---
base_model:
- Etherll/Qwen2.5-7B-della-test
- marcuscedricridia/absolute-o1-7b
- marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.1-1M
- Qwen/Qwen2.5-7B-Instruct
- suayptalha/Clarus-7B-v0.2
- marcuscedricridia/sbr-o1-7b
- marcuscedricridia/Yell-Qwen2.5-7B-Coder
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) as a base.

### Models Merged

The following models were included in the merge:
* [Etherll/Qwen2.5-7B-della-test](https://huggingface.co/Etherll/Qwen2.5-7B-della-test)
* [marcuscedricridia/absolute-o1-7b](https://huggingface.co/marcuscedricridia/absolute-o1-7b)
* [marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.1-1M](https://huggingface.co/marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.1-1M)
* [suayptalha/Clarus-7B-v0.2](https://huggingface.co/suayptalha/Clarus-7B-v0.2)
* [marcuscedricridia/sbr-o1-7b](https://huggingface.co/marcuscedricridia/sbr-o1-7b)
* [marcuscedricridia/Yell-Qwen2.5-7B-Coder](https://huggingface.co/marcuscedricridia/Yell-Qwen2.5-7B-Coder)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock  
base_model: Qwen/Qwen2.5-7B-Instruct  
models:  
  - model: marcuscedricridia/sbr-o1-7b
  - model: marcuscedricridia/absolute-o1-7b
  - model: marcuscedricridia/Hush-Qwen2.5-7B-RP-v1.1-1M
  - model: marcuscedricridia/Yell-Qwen2.5-7B-Coder
  - model: Etherll/Qwen2.5-7B-della-test
  - model: suayptalha/Clarus-7B-v0.2
dtype: bfloat16  
tokenizer_source: base  
int8_mask: true  
normalize: true  
name: Hush-Qwen2.5-7B-MST-v1.1

```
