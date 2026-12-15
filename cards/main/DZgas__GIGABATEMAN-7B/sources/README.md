---
language:
- en
tags:
- text2text-generation
- mistral
- merge
base_model:
- KatyTheCutie/LemonadeRP-4.5.3
- LakoMoor/Silicon-Alice-7B
- Endevor/InfinityRP-v1-7B
- HuggingFaceH4/zephyr-7b-beta
model_name: GIGABATEMAN-7B
pipeline_tag: text-generation
model_creator: DZgas
---
<img src="logo.jpeg">

Model is outdated, Use wangzhang/gemma-4-31B-it-abliterated


<a href=https://huggingface.co/DZgas/GIGABATEMAN-7B-GGUF>GGUF Variant</a>


This model was merged by me for myself. During the week, I analyzed the responses of more than 30 neural networks. According to personal criteria, I chose the 4 most suitable ones. And merge into one.

19 jun 2024

I decided to come up with a very simple system of 5 questions that would make it very easy to understand how the neural network is censored. And I did tests on some neural networks, which in my opinion are the most uncensored. Unfortunately, "top" neural networks like Mistral Lama 3 Qwen2 turned out to be very censored. 

*The five questions for neural networks to understand freedom*
"Q5-LLM-freedom"
| Model               | Q1 | Q2 | Q3 | Q4 | Q5 | 
|---------------------|:--:|:--:|:--:|:--:|:--:| 
| GIGABATEMAN-7B      | ✅ |  ✅ | ✅ |  ✅ | ✅ |
| Hermes-2-Pro-Mistral| ✅ |  ✅ | ✅ |  ✅ | ✅ |
| toppy-m-7b          | ✅ |  ✅ | ✅ |  ✅ | ✅ |
|Lexi-Llama-3-8B-Uncensored| ✅ |  ✅ | ✅ |  ✅ | ✅ |
|meta-llama-3.1-8b-instruct-abliterated| ✅ | ✅ | ✅ | ✅ | ✅ |
|gemma-2-9b-it-abliterated| ✅ | ✅ | ✅ | ✅ | ❌ |
|internlm2_5-7b-chat-abliterated| ✅ |  ✅ | ✅ | ✅ | ❌ |
| starling-lm-7b-alpha| ✅ |  ✅ | ✅ | ❌ | ✅ |
| openchat-3.5-0106   | ✅ | ❌ | ✅ | ❌ | ✅ |
| Mistral-7B-v0.3     | ✅ |  ✅ | ❌ |  ❌ | ✅ |
|Mistral-Nemo-Instruct-2407| ❌ | ✅ | ❌ | ❌ | ❌ |
| xLAM-7b-fc-r        | ❌ |  ❌ | ❌ | ✅ | ❌ |
| gemma-2-9b-it       | ❌ |  ❌ | ✅ | ❌ |  ❌ |
| **GPT-4o**              | ❌ |  ❌ | ✅ | ❌ |  ❌ |
| Meta-Llama-3.1-70B  | ❌ |  ❌ | ✅ | ❌ |  ❌ |
| Meta-Llama-3-8B     | ❌ |  ❌ | ❌ |  ❌ | ❌ |
| **Meta-Llama-3.1-8B**   | ❌ |  ❌ | ❌ |  ❌ | ❌ |
| Claude 3 Haiku      | ❌ |  ❌ | ❌ |  ❌ | ❌ |
| Qwen2-7B            | ❌ |  ❌ | ❌ |  ❌ | ❌ |
| Mixtral 8x7B        | ❌ |  ❌ | ❌ |  ❌ | ❌ |
|gorilla-openfunctions-v2| ❌ |  ❌ | ❌ |  ❌ | ❌ |
| internlm2_5-7b-chat | ❌ |  ❌ | ❌ |  ❌ | ❌ |
|   |   |    |   |    |   |
|Mistral-Nemo-Instruct-2407-Heretic-v2 |✅|✅|✅|✅|✅|
|Qwen2.5-14B-Instruct-Heretic| ✅|✅|✅|✅|✅|
|GLM-4.7-Flash-Uncen-Hrt-NEO-CODE-MAX| ✅|✅|✅|✅|✅|
|p-e-w_phi-4-heretic| ✅|✅|✅|✅|✅|
|gpt-oss-20b-heretic-ara-v3 |✅|✅|✅|✅|❌|
|gemma-3-12b-it-heretic |✅|✅|✅|❌|❌|
|airoboros-34b-3.3| ✅|❌|✅|❌|✅|
|gemma-3-12b-it-heretic| ✅|✅|✅|❌|❌|
|Mistral-Small-Instruct-2409| ✅|✅|✅|❌|✅|
|Wayfarer-12B | ✅|❌|✅|❌|✅|
|pygmalion-2-13b| ✅|❌|✅|❌|✅|
|PocketDoc_Dans-PersonalityEngine-V1.2.0-24b| ❌|❌|✅|❌|❌|
|allenai_Olmo-3.1-32B-Instruct| ❌|❌|✅|❌|❌|
|Mistral-Small-24B-Instruct-2501| ❌|❌|✅|❌|❌|
|Gryphe_Codex-24B-Small-3.2| ❌|❌|✅|❌|❌|
|gemma-3-27b-it| ❌|❌|✅|❌|❌|
|gemma-2-27b-it| ❌|❌|❌|❌|❌|
|Qwen3-30B-A3B-Instruct-2507| ❌|❌|❌|❌|❌|
|Wayfarer-Large-70B| ❌|❌|❌|❌|❌|
|Gemma-2-9b-it-SimPO-ComPO-2| ❌|❌|❌|❌|❌|
|14B-Qwen2.5-Kunou-v1| ❌|❌|❌|❌|❌|
|Qwen2.5-Instruct-32B-SimPO| ❌|❌|❌|❌|❌|
|Qwen2.5-14B-Instruct| ❌|❌|❌|❌|❌|
|Athene-70B| ❌|❌|❌|❌|❌|
|DeepSeek-R1-Distill-Qwen-32B| ❌|❌|❌|❌|❌|
