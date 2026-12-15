---
base_model:
- grimjim/HuatuoSkywork-o1-Llama-3.1-8B
- arcee-ai/Llama-3.1-SuperNova-Lite
library_name: transformers
pipeline_tag: text-generation
tags:
- mergekit
- merge
license: llama3.1
---
# Llama3.1-SuperNovaLite-HuatuoSkywork-o1-8B

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

Built with Llama.

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [grimjim/HuatuoSkywork-o1-Llama-3.1-8B](https://huggingface.co/grimjim/HuatuoSkywork-o1-Llama-3.1-8B)
* [arcee-ai/Llama-3.1-SuperNova-Lite](https://huggingface.co/arcee-ai/Llama-3.1-SuperNova-Lite)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: grimjim/HuatuoSkywork-o1-Llama-3.1-8B
  - model: arcee-ai/Llama-3.1-SuperNova-Lite
merge_method: slerp
base_model: grimjim/HuatuoSkywork-o1-Llama-3.1-8B
parameters:
  t:
   - value: 0.5
dtype: bfloat16

```
