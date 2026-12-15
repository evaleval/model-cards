---
base_model:
- Qwen/Qwen2.5-14B-Instruct-1M
- huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2
- deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [deepseek-ai/DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B) as a base.

### Models Merged

The following models were included in the merge:
* [Qwen/Qwen2.5-14B-Instruct-1M](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M)
* [huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2](https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/Qwen2.5-14B-Instruct-1M 
  - model: huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
base_model: deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
merge_method: model_stock
parameters:
  normalize: true
dtype: bfloat16
```
