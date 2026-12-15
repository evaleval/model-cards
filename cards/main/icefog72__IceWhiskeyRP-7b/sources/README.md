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
- name: Ice0.15-02.10-RP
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
      value: 53.43
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/Ice0.15-02.10-RP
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
      value: 30.13
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/Ice0.15-02.10-RP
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
      value: 5.21
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/Ice0.15-02.10-RP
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
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/Ice0.15-02.10-RP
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
      value: 13.0
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/Ice0.15-02.10-RP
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
      value: 22.96
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=icefog72/Ice0.15-02.10-RP
      name: Open LLM Leaderboard
---
# IceWhiskeyRP-7b (Ice0.15-02.10-RP)

![image/png](https://cdn-uploads.huggingface.co/production/uploads/63407b719dbfe0d48b2d763b/YqaVajM4T4EgwQNjVLj3S.png)

> [!NOTE]
> Rules-lorebook and settings I'm using for this model you can  find **[HERE](https://huggingface.co/icefog72/GeneralInfoToStoreNotModel/tree/main/ByModel/IceWhiskeyRP)**.
>
> Use them as an example and edit to your liking.
				

It shoud handle 16-25k context window, maybe 32k.

[ST Discord thread for feedback](https://discord.com/channels/1100685673633153084/1292383332310712381). Ping me in general chat if you have no access to UNFILTERED section of ST discord.

[ko-fi To buy sweets for my cat :3](https://ko-fi.com/icefog72).

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Exl2 Quants

> [!WARNING]
>- [4.2bpw-exl2](https://huggingface.co/icefog72/IceWhiskeyRP-7b-4.2bpw-exl2)
>- [6.5bpw-exl2](https://huggingface.co/icefog72/IceWhiskeyRP-7b-6.5bpw-exl2)
>- [8bpw-exl2](https://huggingface.co/icefog72/IceWhiskeyRP-7b-8bpw-exl2)

## Thx mradermacher for GGUF

> [!WARNING]
>- [GGUF](https://huggingface.co/mradermacher/IceWhiskeyRP-7b-GGUF)
>- [i1-GGUF](https://huggingface.co/mradermacher/IceWhiskeyRP-7b-i1-GGUF)



## Download

I recommend using the `huggingface-hub` Python library:

```shell
pip3 install huggingface-hub
```

To download the `main` branch to a folder called `IceWhiskeyRP-7b`:

```shell
mkdir IceWhiskeyRP-7b
huggingface-cli download icefog72/IceWhiskeyRP-7b --local-dir IceWhiskeyRP-7b --local-dir-use-symlinks False
```

<details>
  <summary>More advanced huggingface-cli download usage</summary>

If you remove the `--local-dir-use-symlinks False` parameter, the files will instead be stored in the central Hugging Face cache directory (default location on Linux is: `~/.cache/huggingface`), and symlinks will be added to the specified `--local-dir`, pointing to their real location in the cache. This allows for interrupted downloads to be resumed, and allows you to quickly clone the repo to multiple places on disk without triggering a download again. The downside, and the reason why I don't list that as the default option, is that the files are then hidden away in a cache folder and it's harder to know where your disk space is being used, and to clear it up if/when you want to remove a download model.

The cache location can be changed with the `HF_HOME` environment variable, and/or the `--cache-dir` parameter to `huggingface-cli`.

For more documentation on downloading with `huggingface-cli`, please see: [HF -> Hub Python Library -> Download files -> Download from the CLI](https://huggingface.co/docs/huggingface_hub/guides/download#download-from-the-cli).

To accelerate downloads on fast connections (1Gbit/s or higher), install `hf_transfer`:

```shell
pip3 install hf_transfer
```

And set environment variable `HF_HUB_ENABLE_HF_TRANSFER` to `1`:

```shell
mkdir FOLDERNAME
HF_HUB_ENABLE_HF_TRANSFER=1 huggingface-cli download MODEL --local-dir FOLDERNAME --local-dir-use-symlinks False
```

Windows Command Line users: You can set the environment variable by running `set HF_HUB_ENABLE_HF_TRANSFER=1` before the download command.
</details>

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* icefog72/Ice0.14-02.10-RP
* icefog72/Ice0.13-02.10-RP

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: icefog72/Ice0.14-02.10-RP
        layer_range: [0, 32]
      - model: icefog72/Ice0.13-02.10-RP
        layer_range: [0, 32]

merge_method: slerp
base_model: icefog72/Ice0.14-02.10-RP
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5 # fallback for rest of tensors
dtype: bfloat16


```

# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/details_icefog72__Ice0.15-02.10-RP)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |21.40|
|IFEval (0-Shot)    |53.43|
|BBH (3-Shot)       |30.13|
|MATH Lvl 5 (4-Shot)| 5.21|
|GPQA (0-shot)      | 3.69|
|MuSR (0-shot)      |13.00|
|MMLU-PRO (5-shot)  |22.96|

