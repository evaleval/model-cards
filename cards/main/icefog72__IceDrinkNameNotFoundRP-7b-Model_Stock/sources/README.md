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
model-index:
- name: IceDrinkNameNotFoundRP-7b-Model_Stock
  results:
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: IFEval (0-Shot)
      type: HuggingFaceH4/ifeval
      args:
        num_few_shot: 0
    metrics:
    - type: inst_level_strict_acc and prompt_level_strict_acc
      value: 51.3
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: BBH (3-Shot)
      type: BBH
      args:
        num_few_shot: 3
    metrics:
    - type: acc_norm
      value: 30.67
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MATH Lvl 5 (4-Shot)
      type: hendrycks/competition_math
      args:
        num_few_shot: 4
    metrics:
    - type: exact_match
      value: 5.66
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: GPQA (0-shot)
      type: Idavidrein/gpqa
      args:
        num_few_shot: 0
    metrics:
    - type: acc_norm
      value: 3.69
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MuSR (0-shot)
      type: TAUR-Lab/MuSR
      args:
        num_few_shot: 0
    metrics:
    - type: acc_norm
      value: 13.65
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MMLU-PRO (5-shot)
      type: TIGER-Lab/MMLU-Pro
      config: main
      split: test
      args:
        num_few_shot: 5
    metrics:
    - type: acc
      value: 22.94
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock
      name: Open LLM Leaderboard
---
# IceDrinkNameNotFoundRP-7b-Model_Stock

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using icefog72\IceTea21EnergyDrinkRPV13-DPOv3 as a base.

### Models Merged

The following models were included in the merge:
* icefog72\IceDrinkNameGoesHereRP-7b-Model_Stock
* icefog72\IceSakeV12-DPOv2

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
- model: icefog72\IceTea21EnergyDrinkRPV13-DPOv3
- model: icefog72\IceDrinkNameGoesHereRP-7b-Model_Stock
- model: icefog72\IceSakeV12-DPOv2
merge_method: model_stock
base_model: icefog72\IceTea21EnergyDrinkRPV13-DPOv3
dtype: bfloat16
```

# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/details_icefog72__IceDrinkNameNotFoundRP-7b-Model_Stock)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |21.32|
|IFEval (0-Shot)    |51.30|
|BBH (3-Shot)       |30.67|
|MATH Lvl 5 (4-Shot)| 5.66|
|GPQA (0-shot)      | 3.69|
|MuSR (0-shot)      |13.65|
|MMLU-PRO (5-shot)  |22.94|

