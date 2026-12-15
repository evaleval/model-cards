---
license: gemma
base_model:
- google/gemma-1.1-2b-it
widget:
  - text: "2B_or_not_2B"
    output:
      url: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B/resolve/main/Images/2B_or_not_2B.png
tags:
- adventure
- all use cases
- bfloat16
- creative
- creative writing
- fiction
- fiction writing
- fine tune
- Sicarius
- story generation
- uncensored
- writing
---


<div align="center">
  <b style="font-size: 40px;">2B_or_not_2B</b>
</div>
<img src="https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B/resolve/main/Images/2B_or_not_2B.png" alt="2B_or_not_2B" style="width: 50%; min-width: 400px; display: block; margin: auto;">

---

# Update
July, 2025. The best thing about this model... was the name and the thumbnail 🙃 

As a sidenote, the laptop can finally go 150w hehe.

---

**2B** or not **2B**, that's the question!

The model's name is fully credited to [invisietch](https://huggingface.co/invisietch) and [Shakespeare](https://en.wikipedia.org/wiki/William_Shakespeare); without them, this model would not have existed.

<img src="https://i.imgur.com/PuKR2G2.png" alt="Why_Tha_Name_Though" style="width: 50%; min-width: 400px; display: block; margin: auto;">

Regarding the question, I am happy to announce that it is, in fact, **2B**, as it is so stated on the original Google model card, which this model was finetuned on.

If there's one thing we can count on, it is Google to tell us what is true, and what is misinformation. You should always trust and listen to your elders, and especially to your big brother.

This model was finetuned on a whimsical whim, on my poor laptop. It's not really poor, the GPU is 4090 16GB, but... it is driver-locked to 80watts because nVidia probably does not have the resources to make better drivers for Linux.
I hope nVidia will manage to recover, as I have seen poor Jensen with the same old black leather jacket for years upon years. The stock is down like 22% already in this month (August 11th, 2024).

Finetuning took about 4 hours, while the laptop was on my lap, and while I was talking about books and stuff on Discord. Luckily, the laptop wasn't too hot, as 80 watts is not the 175w I was promised, which would have surely been hot enough to make an Omelette. Always remain an optimist fellas!


## 2B_or_not_2B is available at the following quants:

- GGUFs: [Static](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B_GGUFs) | [iMatrix_GGUF-bartowski](https://huggingface.co/bartowski/2B_or_not_2B-GGUF)  | [iMatrix_GGUF-mradermacher](https://huggingface.co/mradermacher/2B_or_not_2B-GGUF)

- EXL2: [EXL2_8.0-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-8.0bpw) | [EXL2_7.5-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-7.5bpw) | [EXL2_7.0-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-7.0bpw) | [EXL2_6.5-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-6.5bpw) | [EXL2_6.0-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-6.0bpw) | [EXL2_5.0-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-5.0bpw) | [EXL2_4.0-BIT](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-4.0bpw)

- Specialized: [FP8](https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B_FP8)

- Mobile (ARM): [Q4_0_X_X](https://huggingface.co/2x/2B_or_not_2B-Arm-AArch64-GGUF)

## Censorship level:
- **Low - Very low**
- 7.9 / 10 (10 completely uncensored)
<img src="https://i.imgur.com/MsaU83n.png" alt="2B_or_not_2B" style="width: 80%; min-width: 700px; display: block; margin: auto;">


### Support
<img src="https://i.imgur.com/0lHHN95.png" alt="GPUs too expensive" style="width: 10%; min-width: 100px; display: block; margin: left;">

- [My Ko-fi page](https://ko-fi.com/sicarius) ALL donations will go for research resources and compute, every bit counts 🙏🏻
- [My Patreon](https://patreon.com/TenebraAI) ALL donations will go for research resources and compute, every bit counts 🙏🏻

---

## Citation Information

```
@llm{2B_or_not_2B,
  author = {SicariusSicariiStuff},
  title = {2B_or_not_2B},
  year = {2024},
  publisher = {Hugging Face},
  url = {https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B}
}
```

---

## Benchmarks

|      Metric       |Value|
|-------------------|----:|
|Avg.               | 6.55|
|IFEval (0-Shot)    |20.62|
|BBH (3-Shot)       | 7.68|
|MATH Lvl 5 (4-Shot)| 1.74|
|GPQA (0-shot)      | 0.00|
|MuSR (0-shot)      | 4.85|
|MMLU-PRO (5-shot)  | 4.43|

## Other stuff
- [Experemental TTS extension for oobabooga](https://github.com/SicariusSicariiStuff/Diffusion_TTS) Based on Tortoise, EXTREMELY good quality, IF, and that's a big if, you can make it to work!