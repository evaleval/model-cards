---
base_model:
- Qwen/Qwen2.5-32B-Instruct
library_name: transformers
tags:
- mergekit
license: mit
language:
- en
pipeline_tag: text-generation
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Qwen/Qwen2.5-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct) as a base.

### Models Merged

The following models were included in the merge:
* [allura-org/Qwen2.5-32b-RP-Ink](https://huggingface.co/allura-org/Qwen2.5-32b-RP-Ink)
* [fblgit/TheBeagle-v2beta-32B-MGS](https://huggingface.co/fblgit/TheBeagle-v2beta-32B-MGS)
* [Qwen/Qwen2.5-Coder-32B](https://huggingface.co/Qwen/Qwen2.5-Coder-32B)
* [Qwen/QwQ-32B-Preview](https://huggingface.co/Qwen/QwQ-32B-Preview)
* [tanliboy/lambda-qwen2.5-32b-dpo-test](https://huggingface.co/tanliboy/lambda-qwen2.5-32b-dpo-test)
* [huihui-ai/QwQ-32B-Preview-abliterated](https://huggingface.co/huihui-ai/QwQ-32B-Preview-abliterated)
* [Qwen/Qwen2.5-32B](https://huggingface.co/Qwen/Qwen2.5-32B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Qwen/QwQ-32B-Preview #logic
  - model: huihui-ai/QwQ-32B-Preview-abliterated #uncensored
  - model: Qwen/Qwen2.5-32B #text generation
  - model: Qwen/Qwen2.5-32B-Instruct #chat assistant
  - model: Qwen/Qwen2.5-Coder-32B #coding
  - model: fblgit/TheBeagle-v2beta-32B-MGS #math
  - model: tanliboy/lambda-qwen2.5-32b-dpo-test #dpo
  - model: allura-org/Qwen2.5-32b-RP-Ink # RP
merge_method: model_stock
base_model: Qwen/Qwen2.5-32B-Instruct
normalize: true
int8_mask: true
dtype: bfloat16
```