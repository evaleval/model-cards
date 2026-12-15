---
base_model:
- DreadPoor/BaeZel_1.1-8B-Model_Stock
- FuseAI/FuseChat-Llama-3.1-8B-SFT
- DreadPoor/Aspire-8B-model_stock
- DreadPoor/ONeil-model_stock-8B
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
model-index:
- name: Derivative-8B-Model_Stock
  results:
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: IFEval (0-Shot)
      type: wis-k/instruction-following-eval
      split: train
      args:
        num_few_shot: 0
    metrics:
    - type: inst_level_strict_acc and prompt_level_strict_acc
      value: 76.67
      name: averaged accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=DreadPoor%2FDerivative-8B-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: BBH (3-Shot)
      type: SaylorTwift/bbh
      split: test
      args:
        num_few_shot: 3
    metrics:
    - type: acc_norm
      value: 34.25
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=DreadPoor%2FDerivative-8B-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MATH Lvl 5 (4-Shot)
      type: lighteval/MATH-Hard
      split: test
      args:
        num_few_shot: 4
    metrics:
    - type: exact_match
      value: 17.52
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=DreadPoor%2FDerivative-8B-Model_Stock
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: GPQA (0-shot)
      type: Idavidrein/gpqa
      split: train
      args:
        num_few_shot: 0
    metrics:
    - type: acc_norm
      value: 8.95
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=DreadPoor%2FDerivative-8B-Model_Stock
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
      value: 11.61
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=DreadPoor%2FDerivative-8B-Model_Stock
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
      value: 31.23
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=DreadPoor%2FDerivative-8B-Model_Stock
      name: Open LLM Leaderboard
---
# merge

![image/gif](https://cdn-uploads.huggingface.co/production/uploads/632149f88c0da827c72dccde/hZThuSFhVPsMfSWNR_M-J.gif)

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [FuseAI/FuseChat-Llama-3.1-8B-SFT](https://huggingface.co/FuseAI/FuseChat-Llama-3.1-8B-SFT) as a base.

### Models Merged

The following models were included in the merge:
* [DreadPoor/BaeZel_1.1-8B-Model_Stock](https://huggingface.co/DreadPoor/BaeZel_1.1-8B-Model_Stock)
* [DreadPoor/Aspire-8B-model_stock](https://huggingface.co/DreadPoor/Aspire-8B-model_stock)
* [DreadPoor/ONeil-model_stock-8B](https://huggingface.co/DreadPoor/ONeil-model_stock-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: DreadPoor/Aspire-8B-model_stock
  - model: DreadPoor/ONeil-model_stock-8B
  - model: DreadPoor/BaeZel_1.1-8B-Model_Stock
merge_method: model_stock
base_model: FuseAI/FuseChat-Llama-3.1-8B-SFT
normalize: false
filter_wise: true
chat_template: "auto"
int8_mask: true
dtype: bfloat16

```
# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/DreadPoor__Derivative-8B-Model_Stock-details)!
Summarized results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/contents/viewer/default/train?q=DreadPoor%2FDerivative-8B-Model_Stock&sort[column]=Average%20%E2%AC%86%EF%B8%8F&sort[direction]=desc)!

|      Metric       |Value (%)|
|-------------------|--------:|
|**Average**        |    30.04|
|IFEval (0-Shot)    |    76.67|
|BBH (3-Shot)       |    34.25|
|MATH Lvl 5 (4-Shot)|    17.52|
|GPQA (0-shot)      |     8.95|
|MuSR (0-shot)      |    11.61|
|MMLU-PRO (5-shot)  |    31.23|

