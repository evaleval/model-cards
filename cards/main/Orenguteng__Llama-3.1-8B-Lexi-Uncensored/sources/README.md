---
license: llama3.1
---

LLM Leaderboard 2 results:
---
Lexi suggests that simply uncensoring the LLM makes it smarter. The dataset used to tune this model does not contain any "new knowledge" or any contamination whatsoever, yet, we see the evaluation scores shot up when we get rid of biases and refusals.

Lexi not only retains the original instruct, but it beats it.

![image/png](https://cdn-uploads.huggingface.co/production/uploads/644ad182f434a6a63b18eee6/4S66-wmaZf-xX_HzQQMNg.png)

NOTE: UGI Leaderboard

The UGI Leaderboard runs the Q4 for its evaluations which results in bad results for this model. As noted, the Q4 has issues retaining the fine tuning for some reasons ends up not as good, which will be fixed for V3.

V2 has been released, I recommend you download the new version:
---

https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2


![image/png](https://cdn-uploads.huggingface.co/production/uploads/644ad182f434a6a63b18eee6/92b8rBqTPfKhPSwJUE1Rq.png)



This model is based on Llama-3.1-8b-Instruct, and is governed by [META LLAMA 3.1 COMMUNITY LICENSE AGREEMENT](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE)

Lexi is uncensored, which makes the model compliant. You are advised to implement your own alignment layer before exposing the model as a service. It will be highly compliant with any requests, even unethical ones. 

You are responsible for any content you create using this model. Please use it responsibly.

Lexi is licensed according to Meta's Llama license. I grant permission for any use, including commercial, that falls within accordance with Meta's Llama-3 license.

IMPORTANT:
---
Use the same template as the official Llama 3.1 8B instruct.
System tokens must be present during inference, even if you set an empty system message. If you are unsure, just add a short system message as you wish.

Feedback:
---
If you find any issues or have suggestions for improvements, feel free to leave a review and I will look into it for upcoming improvements and next version.


![image/png](https://cdn-uploads.huggingface.co/production/uploads/644ad182f434a6a63b18eee6/uqJv-R1LeJEfMxi1nmTH5.png)

