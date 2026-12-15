---
license: cc-by-nc-4.0
base_model:
- cgato/Nemo-12b-Humanize-KTO-Experimental-Latest
- crestf411/MN-Slush
library_name: transformers
tags:
- mergekit
- merge

---
# What is this?

Simple merge, I can say it's good enough to play RP, ERP, but decent. 

Eval scores better than [WolfFrame](https://huggingface.co/DoppelReflEx/MN-12B-WolFrame), but I can't tell how good is it.

Overall, very nice-to-try model. 😁

GGUF here, https://huggingface.co/mradermacher/MN-12B-Kakigori-GGUF

Imatrix here, https://huggingface.co/mradermacher/MN-12B-Kakigori-i1-GGUF

My own Q6_K: https://huggingface.co/DoppelReflEx/MN-12B-Kakigori-Q6_K-GGUF

<details>
  <summary>Merge Detail</summary>
  <p>
    ### Models Merged

The following models were included in the merge:
* [cgato/Nemo-12b-Humanize-KTO-Experimental-Latest](https://huggingface.co/cgato/Nemo-12b-Humanize-KTO-Experimental-Latest)
* [crestf411/MN-Slush](https://huggingface.co/crestf411/MN-Slush)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: cgato/Nemo-12b-Humanize-KTO-Experimental-Latest
  - model: crestf411/MN-Slush
merge_method: slerp
base_model: crestf411/MN-Slush
parameters:
  t: [0, 0.1, 0.2, 0.25, 0.25, 0.2, 0.1, 0]
dtype: bfloat16
tokenizer_source: base


```
  </p>
</details>


