---
library_name: transformers
license: apache-2.0
datasets:
- nbeerbower/Schule-DPO
base_model:
- nbeerbower/mistral-nemo-kartoffel-12B
---

# Kartoffel-Deepfry-12B

[mistral-nemo-kartoffel-12B](https://huggingface.co/nbeerbower/mistral-nemo-kartoffel-12B) finetuned on [Schule-DPO](https://huggingface.co/datasets/nbeerbower/Schule-DPO)

### Method

[QLoRA ORPO tuned](https://mlabonne.github.io/blog/posts/2024-04-19_Fine_tune_Llama_3_with_ORPO.html) with 1x RTX A6000 for 5 epochs. Rank 16 LoRA 32 alpha, 2e-4 learning rate cosine schedule.