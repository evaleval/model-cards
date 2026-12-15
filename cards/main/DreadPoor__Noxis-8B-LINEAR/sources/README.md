---
base_model:
- DreadPoor/Heart_Stolen-8B-Model_Stock
- DreadPoor/ichor_1.3-8B-Model_Stock
- DreadPoor/Aspire-8B-model_stock
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Linear](https://arxiv.org/abs/2203.05482) merge method.

### Models Merged

The following models were included in the merge:
* [DreadPoor/Heart_Stolen-8B-Model_Stock](https://huggingface.co/DreadPoor/Heart_Stolen-8B-Model_Stock)
* [DreadPoor/ichor_1.3-8B-Model_Stock](https://huggingface.co/DreadPoor/ichor_1.3-8B-Model_Stock)
* [DreadPoor/Aspire-8B-model_stock](https://huggingface.co/DreadPoor/Aspire-8B-model_stock)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: DreadPoor/Heart_Stolen-8B-Model_Stock
    parameters:
      weight: 1.0
  - model: DreadPoor/ichor_1.3-8B-Model_Stock
    parameters:
      weight: 1.0
  - model: DreadPoor/Aspire-8B-model_stock
    parameters:
      weight: 1.0
merge_method: linear
normalize: false
int8_mask: true
dtype: bfloat16

```
