---
license: cc-by-nc-4.0
base_model:
- DoppelReflEx/MN-12B-Mimicore-GreenSnake
- cgato/Nemo-12b-Humanize-KTO-Experimental-Latest
- Epiculous/Violet_Twilight-v0.2
- IntervitensInc/Mistral-Nemo-Base-2407-chatml
library_name: transformers
tags:
- mergekit
- merge

---
Version: [Miyuri](https://huggingface.co/DoppelReflEx/MN-12B-FoxFrame-Miyuri) - [Yukina](#) - [Shinori](https://huggingface.co/DoppelReflEx/MN-12B-FoxFrame-Shinori)

# What is this?

A very nice merge series, to be real. I have test this and got the good result so far.

In my test character card, it's give me an **light tsundere and yandere** girl, LOL. You should try it too, or try any version you like most.

Good for RP,ERP.

PS: Sometimes, it have cgato/Nemo-12b-Humanize-KTO-Experimental-Latest but that ```<|im_end|>``` token will appear and you must write some word or reroll the message.

## Template? ChatML, of course!

<details>
  <summary>Merge Detail</summary>
  <p>
### Models Merged

The following models were included in the merge:
* [DoppelReflEx/MN-12B-Mimicore-GreenSnake](https://huggingface.co/DoppelReflEx/MN-12B-Mimicore-GreenSnake)
* [cgato/Nemo-12b-Humanize-KTO-Experimental-Latest](https://huggingface.co/cgato/Nemo-12b-Humanize-KTO-Experimental-Latest)
* [Epiculous/Violet_Twilight-v0.2](https://huggingface.co/Epiculous/Violet_Twilight-v0.2)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
 - model: cgato/Nemo-12b-Humanize-KTO-Experimental-Latest
   parameters:
     density: 0.9
     weight: 1
 - model: DoppelReflEx/MN-12B-Mimicore-GreenSnake
   parameters:
     density: 0.5
     weight: 0.7
 - model: Epiculous/Violet_Twilight-v0.2
   parameters:
     density: 0.7
     weight: 0.5
merge_method: dare_ties
base_model: IntervitensInc/Mistral-Nemo-Base-2407-chatml
tokenizer_source: base

```
</p>
</summary>