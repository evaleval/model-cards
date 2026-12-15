---
base_model:
- nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B-v2
- nothingiisreal/MN-12B-Starcannon-v3
- anthracite-org/magnum-v4-12b
- Fizzarolli/MN-12b-Sunrose
library_name: transformers
tags:
- mergekit
- merge

---


![image/png](https://cdn-uploads.huggingface.co/production/uploads/64be962a38953777feaabfc0/DncyZQ6V2NAEfFeEerxcw.png)


# Inferor

My first merge yay!

#### This was made thanks to [infermatic.ai](https://infermatic.ai/)

### Recommended settings on: [Infermatic/MN 12B Inferor v0.0 Article](https://infermatic.ai/infermatic-mn-12b-inferor-v0-0/)

Thanks everyone that is using it and providing feedback. ily - svak

Our discord server is open for discussions for this model.
---

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [anthracite-org/magnum-v4-12b](https://huggingface.co/anthracite-org/magnum-v4-12b) as a base.

### Models Merged

The following models were included in the merge:
* [nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B-v2](https://huggingface.co/nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B-v2)
* [nothingiisreal/MN-12B-Starcannon-v3](https://huggingface.co/nothingiisreal/MN-12B-Starcannon-v3)
* [Fizzarolli/MN-12b-Sunrose](https://huggingface.co/Fizzarolli/MN-12b-Sunrose)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: anthracite-org/magnum-v4-12b
dtype: bfloat16
merge_method: model_stock
slices:
- sources:
  - layer_range: [0, 40]
    model: Fizzarolli/MN-12b-Sunrose
  - layer_range: [0, 40]
    model: nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B-v2
  - layer_range: [0, 40]
    model: nothingiisreal/MN-12B-Starcannon-v3
  - layer_range: [0, 40]
    model: anthracite-org/magnum-v4-12b
```
