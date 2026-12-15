---
base_model:
- prithivMLmods/Llama-Express.1-Tiny
- Xiaojian9992024/Llama3.2-1B-THREADRIPPER
- huihui-ai/MicroThinker-1B-Preview
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Xiaojian9992024/Llama3.2-1B-THREADRIPPER](https://huggingface.co/Xiaojian9992024/Llama3.2-1B-THREADRIPPER) as a base.

### Models Merged

The following models were included in the merge:
* [prithivMLmods/Llama-Express.1-Tiny](https://huggingface.co/prithivMLmods/Llama-Express.1-Tiny)
* [huihui-ai/MicroThinker-1B-Preview](https://huggingface.co/huihui-ai/MicroThinker-1B-Preview)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Xiaojian9992024/Llama3.2-1B-THREADRIPPER
  - model: huihui-ai/MicroThinker-1B-Preview
  - model: prithivMLmods/Llama-Express.1-Tiny
merge_method: model_stock
base_model: Xiaojian9992024/Llama3.2-1B-THREADRIPPER
dtype: bfloat16
```
