---
license: cc-by-nc-4.0
library_name: transformers
tags:
- mergekit
- merge
- alpaca
- mistral
- not-for-all-audiences
- nsfw
---
# IceDrinkByFrankensteinV3RP

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using H:\FModels\IceDrinkMadeByFrankensteinRP as a base.

### Models Merged

The following models were included in the merge:
* E:\FModels\IceTea21EnergyDrinkRPV13-DPOv3.5
* F:\FModels\IceSomeDrinkNameHereRP-7b-Della

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
- model: H:\FModels\IceDrinkMadeByFrankensteinRP
- model: E:\FModels\IceTea21EnergyDrinkRPV13-DPOv3.5
- model: F:\FModels\IceSomeDrinkNameHereRP-7b-Della
merge_method: model_stock
base_model: H:\FModels\IceDrinkMadeByFrankensteinRP
dtype: bfloat16
```
