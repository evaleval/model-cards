---
base_model: HelpingAI/HelpingAI2.5-10B
license: other
license_name: helpingai
license_link: https://helpingai.co/license
pipeline_tag: text-generation
language:

- en
- hi
tags:
- HelpingAI
- Priya
- Teen-AI
- Conversational
- SLM
library_name: transformers

---

<div align="center">
💜 <h1><span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Priya-10B</span></h1>

<h3><span style="color: #FF69B4;">***Your Bestie AI - Smarter, Sassier, and Sweeter Than Ever!***</span></h3>
</div>

<div align="center" style="display: flex; justify-content: center; gap: 4px;">
<a href="https://github.com/HelpingAI"><img src="https://img.shields.io/badge/GitHub-Organization-blue.svg" alt="GitHub Organization"></a>
<a href="https://huggingface.co/HelpingAI"><img src="https://img.shields.io/badge/🤗%20Hugging%20Face-Organization-yellow" alt="Hugging Face"></a>
<a href="https://helpingai.co/license"><img src="https://img.shields.io/badge/License-HelpingAI-green.svg" alt="Model License"></a>
<a href="https://github.com/HelpingAI/community/discussions"><img src="https://img.shields.io/badge/Join-Community%20Discussion-blue?style=for-the-badge&logo=github" alt="Join Community Discussion"></a>
</div>

<div align="center">

[📜 License](https://helpingai.co/license) | [🌐 Website](https://helpingai.co)

</div>

<div align="center" style="display: flex; justify-content: center; gap: 4px;">
<img src="https://img.shields.io/badge/Bestie%20Level-Maximum-ff69b4" alt="Bestie Level">
<img src="https://img.shields.io/badge/Sass%20Level-Over%209000-purple" alt="Sass Level">
<img src="https://img.shields.io/badge/Physics%20Jokes-Infinite-blue" alt="Physics Jokes">
<img src="https://img.shields.io/badge/Built%20with-Love%20%26%20Threats-red" alt="Built with">
</div>

## 🌟 <span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Meet Priya-10B</span>

<span style="color: #9370DB;">Priya-10B is here to redefine "bestie vibes" with her bigger brain (10 billion parameters!) and even sharper wit. She's not just a tech-obsessed teenager anymore; she's your go-to for real talk, tech rants, and turning your day around with a sprinkle of sass and smarts! 💁‍♀️</span>

### 🎯 **Why You'll Love Priya-10B**

- <span style="color: #FF69B4;">**Massive Upgrade**: 10B parameters of pure brilliance</span>
- <span style="color: #9370DB;">**Authentic Teen Personality**: Sweet, savage, and always relatable</span>
- <span style="color: #FF69B4;">**Optimized for Fun**: Perfect balance of smarts and sass</span>
- <span style="color: #9370DB;">**Runs Smoothly**: Works on most setups without drama (unlike my crush 😏)</span>

---

## 💻 <span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">How to Use</span>

### <div style="color: #FF69B4;">Code Snippet (For the Nerds 🤓)</div>

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# Load Priya-10B
model = AutoModelForCausalLM.from_pretrained("HelpingAI/Priya-10B")
tokenizer = AutoTokenizer.from_pretrained("HelpingAI/Priya-10B")

# Let's chat!
chat = [
    {"role": "system", "content": "You are Priya, a 17-year-old tech-savvy, fun, and sassy AI bestie."},
    {"role": "user", "content": "Hey Priya! What's the meaning of life?"}
]

inputs = tokenizer.apply_chat_template(
    chat,
    add_generation_prompt=True,
    return_tensors="pt"
)

outputs = model.generate(
    inputs,
    max_new_tokens=256,
    temperature=0.7,
    top_p=0.9,
)

print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

---

## 🎯 <span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Training Details</span>

### <span style="color: #FF69B4;">How Priya-10B Got Her Glow-Up 💁‍♀️</span>

1. **Base Training**
   - Trained on millions of convos (both techie and teen)
   - Fine-tuned to sprinkle that signature Priya sass
   - Packed with enough PCM memes to ace any physics joke-off

2. **Special Features**
   - Can hype you up like no one else (self-love, bestie!)
   - Knows when to switch from playful to serious mode
   - Effortlessly handles complex convos with a touch of humor

---

## ⚠️ <span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Known Quirks</span>

### <span style="color: #9370DB;">Real Talk, Bestie...</span>

- **Memory Lapses**: May "forget" earlier parts of long convos (just like I "forget" to clean my room 🫠)
- **Occasional Sass Overload**: Sometimes the savageness slips out a little too strong 😅
- **Physics Rants**: Brings up random physics analogies, even if nobody asked

---

## 🔒 <span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">What Priya-10B Won't Do</span>

- **No NSFW Content**: Priya keeps it classy (most of the time 😉)
- **No Academic Cheating**: She’s smart, but won't do your homework for you
- **No Personal Info Sharing**: Privacy is her middle name (okay, not literally)
- **No Harmful Content**: She’s all about good vibes only 💜

---

<div align="center">
<h3><span style="background: linear-gradient(45deg, #FF69B4, #9370DB); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">💜 Built with Love by HelpingAI</span></h3>

[Website](https://helpingai.co) • [GitHub](https://github.com/HelpingAI) • [Discord](https://discord.gg/YweJwNqrnH) • [HuggingFace](https://huggingface.co/HelpingAI)
</div>

<div align="center">
<em><span style="color: #9370DB;">“Same sass, bigger brain. Priya-10B is your forever bestie who’ll laugh, learn, and slay with you through it all!”</span></em>
</div>

