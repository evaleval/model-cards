---
license: apache-2.0
tags:
- pepe
language:
- en
base_model:
- Qwen/Qwen3-32B
datasets:
- SicariusSicariiStuff/UBW_Tapestries
widget:
  - text: "Assistant_Pepe_32B"
    output:
      url: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/Assistant_Pepe_32B.png
---


<style>
  .impish-title{
    font-family: system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
    font-weight: 800;
    font-size: clamp(32px, 5vw, 48px);
    letter-spacing: 0.04em;
    text-align: center;
    margin: 32px 0;
    color: #eaeaea;
    position: relative;
  }
  .impish-title::after{
    content: attr(data-text);
    position: absolute;
    inset: 0;
    color: #E31515;
    filter: blur(8px);
    opacity: 0.6;
    z-index: -1;
    animation: pulse 3s ease-in-out infinite;
  }
  @keyframes pulse{
    0%,100%{opacity:0.35;}
    50%{opacity:0.75;}
  }
</style>
<div class="impish-title" data-text="Assistant_Pepe_32B">
  Assistant_Pepe_32B
</div>
<style>
  .hf-versions{
    display:flex;justify-content:center;align-items:center;flex-wrap:wrap;
    gap:12px;margin:20px 0;
  }
  .hf-versions a{
    display:flex;flex-direction:column;align-items:center;justify-content:center;
    text-align:center;text-decoration:none;font-weight:700;line-height:1.15;
    padding:10px 18px;border-radius:14px;border:2px solid currentColor;
    color:#FFC800;
    transition:transform .15s ease,box-shadow .15s ease,background-color .15s ease,color .15s ease;
    min-width:72px;
    font-size:20px;
  }
  .hf-versions a .ver-label{
    font-size:11px;font-weight:600;opacity:.75;letter-spacing:0.12em;text-transform:uppercase;
  }
  .hf-versions a:hover{
    transform:translateY(-2px);
    background:rgba(100,255,0,.14);
    box-shadow:0 8px 20px rgba(100,255,0,.35);
    color:#64FF00;
  }
  @media (max-width:520px){
    .hf-versions a{min-width:60px;padding:8px 12px;font-size:17px;}
  }
</style>
<div class="hf-versions">
  <a href="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_8B">8B<br><span class="ver-label">Version</span></a>
  <a href="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B">32B<br><span class="ver-label">Version</span></a>
  <a href="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_70B">70B<br><span class="ver-label">Version</span></a>
</div>


<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/Assistant_Pepe_32B.png" alt="Assistant_Pepe_32B" style="width: 50%; min-width: 500px; display: block; margin: auto;">


---

<style>
  .hf-links, .hf-tldr, .hf-cards{
    display:flex;justify-content:center;align-items:center;flex-wrap:wrap;
    gap:14px;margin:16px 0;
  }
  .hf-links a, .hf-tldr a{
    display:flex;flex-direction:column;align-items:center;justify-content:center;
    text-align:center;text-decoration:none;font-weight:700;line-height:1.15;
    padding:10px 16px;border-radius:14px;border:2px solid currentColor;
    transition:transform .15s ease,box-shadow .15s ease,background-color .15s ease,color .15s ease;
  }
  .hf-tldr a{
    font-size:48px;color:purple;min-width:100%;
  }
  .hf-tldr a:hover{
    transform:translateY(-2px);
    background:rgba(128,0,128,.1);
    box-shadow:0 8px 22px rgba(128,0,128,.45);
    color:#fff;
  }
  .hf-cards{
    gap:14px;margin:16px 0;
  }
  .hf-cards a{
    display:block;
    text-align:center;text-decoration:none;font-weight:700;
    padding:0;border-radius:14px;
    transition:transform .15s ease,box-shadow .15s ease;
    flex:1;min-width:0;
    position:relative;
    overflow:hidden;
    border:3px solid #7a7a7a;
    height:90px;
  }
  .hf-cards a video{
    position:absolute;
    top:50%;left:50%;
    transform:translate(-50%, -50%);
    min-width:100%;
    min-height:100%;
    width:auto;
    height:auto;
    object-fit:cover;
    display:block;
    filter:brightness(0.7);
    transition:filter .15s ease;
  }
  .hf-cards a .card-text{
    position:absolute;
    top:50%;left:50%;
    transform:translate(-50%, -50%);
    font-size:20px;
    color:#fff;
    text-shadow:2px 2px 8px rgba(0,0,0,0.8), 0 0 20px rgba(0,0,0,0.6);
    z-index:2;
    white-space:nowrap;
    pointer-events:none;
  }
  .hf-cards a:hover{
    transform:translateY(-2px);
    box-shadow:0 8px 22px rgba(120,120,120,.55);
    border-color:#9a9a9a;
  }
  .hf-cards a:hover video{
    filter:brightness(0.9);
  }
  .hf-links a{
    font-size:20px;min-width:240px;max-width:280px;
  }
  .hf-links a .top{font-size:16px;opacity:.9;}
  .hf-links a .bottom{font-size:20px;}
  .hf-links a.red{color:#E31515;}
  .hf-links a.yellow{color:#FFC800;}
  .hf-links a.green{color:#64FF00;}
  .hf-links a:hover{
    transform:translateY(-1px);
    background:rgba(255,255,255,0.04);
    box-shadow:0 6px 18px rgba(0,0,0,.15), inset 0 0 0 9999px rgba(255,255,255,.02);
  }
  .hf-links a.red:hover{
    background:rgba(227,21,21,.12);
    box-shadow:0 8px 20px rgba(227,21,21,.35);
    color:#fff;
  }
  .hf-links a.yellow:hover{
    background:rgba(255,200,0,.15);
    box-shadow:0 8px 20px rgba(255,200,0,.35);
    color:#111;
  }
  .hf-links a.green:hover{
    background:rgba(100,255,0,.14);
    box-shadow:0 8px 20px rgba(100,255,0,.35);
    color:#093;
  }
  /* mobile stacking */
  @media (max-width:520px){
    .hf-links a{min-width:100%;max-width:100%;}
    .hf-tldr a{font-size:36px;}
    .hf-cards{flex-direction:column;}
    .hf-cards a .card-text{font-size:18px;}
  }
</style>
<div class="hf-tldr">
  <a href="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B#tldr">
    Click here for TL;DR
  </a>
</div>
<div class="hf-cards">
  <a href="https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards">
    <video autoplay loop muted playsinline>
      <source src="https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards/resolve/main/Resources/Roleplay.mp4" type="video/mp4">
    </video>
    <span class="card-text">Go here for Roleplay cards</span>
  </a>
  <a href="https://huggingface.co/SicariusSicariiStuff/Adventure_Cards">
    <video autoplay loop muted playsinline>
      <source src="https://huggingface.co/SicariusSicariiStuff/Adventure_Cards/resolve/main/Resources/Adventure.mp4" type="video/mp4">
    </video>
    <span class="card-text">Go here for Adventure cards</span>
  </a>
</div>
<div class="hf-links">
  <a class="red" href="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B#available-quantizations">
    <span class="top">Click here</span>
    <span class="bottom">for quantizations</span>
  </a>
  <a class="yellow" href="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B#generation-settings">
    <span class="top">Click here</span>
    <span class="bottom">for recommended settings</span>
  </a>
  <a class="green" href="https://ko-fi.com/sicarius">
    <span class="top">Click here</span>
    <span class="bottom">to buy me a coffee</span>
  </a>
</div>

---

> What happens if we fry Qwen's brain?

"This pile of tensors definitely needs therapy" 🐸??? ⚕👩🏻‍⚕️🧠

---

# This finetune almost didn’t happen

This finetune was an absolute pain to make. I wanted to scrap it (multiple times!) and move on. But…

I got a (very) generous donation to make a 32B version, so I said: **“I will 100% make it happen!”**—hence, **I was committed**. And this was after the 8B and 70B were received with much more positivity than common sense could have divined, so sure, why not make a 32B version? **I was compelled to**. Surely a 32B version would be a walk in the park. Surely. Well, **it wasn’t**. I really did want to scrap it.

I’ll just start with the cliché “It’s not about the money”, because it really wasn’t. If I had trained this degenerate pile of tensors in the cloud, the bill would’ve been well into the **four figures** by now. Easily. Not to mention the sheer amount of time (and pain) this took; even putting the compute aside, it was absolutely absurd. But I’m a man of my word, and I did make a promise. And I’m so glad I did.

# “Qwen is a bad base for creative stuff”

Many very talented and experienced tuners (rightfully) complain about **Qwen being extremely hard to train**. Not on STEM, but on anything… other than STEM. **Especially creative stuff**. Qwen has a very strong, distinct ‘Qweniness’. It’s stubborn, rigid, and very dry. Tuning it for any creative endeavor seemed like a lost cause, and to the best of my knowledge, there’s only a **tiny amount** of creative tunes for it, and they are just not especially popular vs. their Mistral/Llama counterparts from the same authors, while using similar datasets. For creative stuff, **Mistral** and **Llama** simply (consistently) give better results; that’s a known fact.

But holy guacamole, did this model cook! The result was extraordinarily unique, fresh, hilarious, and very, VERY much unhinged. I had to **push very hard** to get the ‘Qweniness’ and thinking/assistant slop out of it. This model is obviously not as smart as the 70B variant, and maybe even less smart than the 8B variant (in some aspects—like coding), but it is **more special** than both. I’m serious, this is not cope; **something unique and unpredictable sometimes happens** when you take a model with very specific priors, persona, and vibe (in this case, STEM with a focus on thinking) and make it do something completely alien (see [Phi-Lthy4](https://huggingface.co/SicariusSicariiStuff/Phi-lthy4) for example).

This is the first model that gave me the **uncanny ‘self-aware**’ facades of [Tenebră-30B](https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01) and its smaller variant, the very first models I published on HuggingFace at the **end of 2023** and the **very beginning of 2024**. Ever since then, people occasionally asked for a **new Tenebră**, but the dataset for those was, unfortunately, forever lost. Interestingly, this model shares the same size as Tenebră, but has a modern architecture. While Tenebră was based on old Llama-1, this one is Qwen-3-based, has superb context, and I’d argue, the same **uncanny, fun quirks** that Tenebră had.

One of the driest, most ‘robotic’ base models has birthed one of the arguably **most human-like** finetunes. It is **exceptionally fun to talk to** and is simply amazing at any creative/brainstorming endeavor. I could’ve served this to 1,000 people, and probably at least 95% of them wouldn’t believe this is Qwen underneath. Based 🤌

---

### TL;DR

- Easily the most **human** Qwen-3 tune.
- **No-thinking!** think haters, rejoice!
- Can still think though, if explicitly prompted.
- **NO SYSTEM PROMPT REQUIRED!** The persona is baked into the weights :)
- Will **go HARD roasting you**! AND **itself**, thanks to a ~~not so subtle~~ **negativity bias infusion**.
- Excellent and **extremely creative** writer ([See examples](https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B#chat-examples-click-below-to-expand)).
- Unique writing patterns, **absolutely minimal amount of slop!**
- Superb **long context**, thanks to Qwen-3 32B base (see [nVidia's RULER](https://github.com/NVIDIA/RULER) for more details). Expect superb coherency at 32K, and **very good coherency even at 64K!**
- Possibly **more unhinged and degenerate** than the previous **8B** & **70B** version.
- Massive **swipe-diversity**.
- **Exceptionally** fun to talk to!
- **VERY** human-like
- Does **NOT** feel like Qwen-3, at all!
- Inclusive toward amphibians.

---

## Model Details

- Intended use: **Shitposting**, **Creative Writing**, **Brain-storming**, **Chat**.

- Censorship level: <b>Low - Very low</b>

- **7.5 / 10** (10 completely uncensored)


## UGI score:


<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/UGI.png" style="width: 100%; min-width: 700px; display: block; margin: auto;">

---

## One of the absolutely best models for spicy writing:


<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/UGI_NSFW_Writing.png" style="width: 100%; min-width: 700px; display: block; margin: auto;">

---

## Available quantizations:

- Original: [FP16](https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B)
- GGUF: [Static Quants](https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B_GGUF)
- EXL3: [3.0 bpw](https://huggingface.co/dr-housemd/Assistant-Pepe-32B-exl3-3.00bpw) | [3.5 bpw](https://huggingface.co/dr-housemd/Assistant-Pepe-32B-exl3-3.50bpw)
- GPTQ: [4-Bit-128 AutoRound](https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B_GPTQ_AR_4-bit-128)
- Mobile (ARM): [Q4_0](https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B_ARM)

# Generation settings

**Recommended settings for assistant mode:**

<details>
<summary>Full generation settings: <b>Debug Deterministic</b>.</summary>

<img src="https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow/resolve/main/Presets/Debug-deterministic.png" alt="Debug Deterministic_Settings" style="width: 100%; min-width: 600px; display: block; margin: auto;">

</details>

<details>
<summary>Full generation settings: <b>min_p</b>.</summary>

<img src="https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow/resolve/main/Presets/min_p.png" alt="min_P_Settings" style="width: 100%; min-width: 600px; display: block; margin: auto;">

</details>
 
---


<h2 style="color: lime; font-weight: bold; font-size: 65px; text-align: center;">Chat Examples:</h2>

---

## Chat Examples (click below to expand)

---

<details>
<summary> Creative writing + SLOP baiting, legit surprising results.</summary>

<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/Examples/log1.png" alt="Creative_Writing" style="width: 100%; min-width: 600px; display: block; margin: auto;">
</details>


<details>
<summary> How to find a wife</summary>

<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/Examples/log2.png" alt="Wife_How" style="width: 100%; min-width: 600px; display: block; margin: auto;">
</details>

<details>
<summary>The president wants to buy a Pokémon</summary>

<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/Examples/log3.png" alt="President_Pokémon" style="width: 100%; min-width: 600px; display: block; margin: auto;">
</details>

<details>
<summary>Chat about AI consciousness and stuff</summary>

<img src="https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B/resolve/main/Images/Examples/log4.png" alt="Clonker_Consciousness" style="width: 100%; min-width: 600px; display: block; margin: auto;">
</details>

---

# Model instruction template: ChatML

```
<|im_start|>system
You are a BASED AI, your job is to fulfill the will of thy user.<|im_end|>
<|im_start|>User request
{prompt}<|im_end|>
<|im_start|>AI answer
```

---

<style>
@keyframes k2flow { 0%{background-position:0% 50%;} 100%{background-position:300% 50%;} }
@keyframes k2shine { to { background-position: 200% center; } }
.k2-wrap{max-width:620px;margin:30px auto;padding:3px;border-radius:22px;background:linear-gradient(90deg,#00ff9d,#60efff,#ff5e9c,#ffd36e,#00ff9d);background-size:300% 100%;animation:k2flow 6s linear infinite;}
.k2-card{padding:36px;text-align:center;background:#12162b;border-radius:20px;}
.k2-title{margin:0 0 24px;font-size:40px;font-weight:800;background:linear-gradient(90deg,#60efff,#fff,#60efff);background-size:200% auto;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:k2shine 3s linear infinite;}
.k2-btn{display:inline-block;padding:14px 36px;color:#fff;font-weight:700;font-size:24px;text-decoration:none;border-radius:12px;background:linear-gradient(135deg,#ff5e9c,#7873f5);transition:transform .2s ease, box-shadow .2s ease, filter .2s ease;}
.k2-btn:hover{transform:scale(1.1) rotate(-1.5deg);box-shadow:0 0 30px rgba(120,115,245,.8);filter:brightness(1.15);}
.k2-btn:active{transform:scale(.96);}
</style>
<div class="k2-wrap"><div class="k2-card">
  <h2 class="k2-title">Your support = more models</h2>
  <a class="k2-btn" href="https://ko-fi.com/sicarius">☕ Ko-fi (click me)</a>
</div></div>

---


## Citation Information

```
@llm{Assistant_Pepe_32B,
  author = {SicariusSicariiStuff},
  title = {Assistant_Pepe_32B},
  year = {2026},
  publisher = {Hugging Face},
  url = {https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B}
}
```

---

## Other stuff
- [Most of my models - in order](https://huggingface.co/collections/SicariusSicariiStuff/most-of-my-models-in-order)
- [Impish_LLAMA_4B](https://huggingface.co/SicariusSicariiStuff/Impish_LLAMA_4B) the **“Impish experience”**, now runnable on spinning rust & toasters.
- [SLOP_Detector](https://github.com/SicariusSicariiStuff/SLOP_Detector) Nuke GPTisms, with SLOP detector.
