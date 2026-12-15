---
license: llama3.1
library_name: transformers
base_model:
- nbeerbower/Llama-3.1-Saoirse-70B
datasets:
- nbeerbower/Schule-DPO
- nbeerbower/Arkhaios-DPO
- nbeerbower/Purpura-DPO
- antiven0m/physical-reasoning-dpo
- jondurbin/truthy-dpo-v0.1
---

![image/png](https://huggingface.co/nbeerbower/llama3.1-kartoffeldes-70B/resolve/main/cover.png?download=true)

# llama3.1-kartoffeldes-70B

[Llama-3.1-Saoirse-70B](https://huggingface.co/nbeerbower/Llama-3.1-Saoirse-70B) finetuned on various datasets.

### Method

[ORPO tuned](https://mlabonne.github.io/blog/posts/2024-04-19_Fine_tune_Llama_3_with_ORPO.html) with 8x A100 for 2 epochs.