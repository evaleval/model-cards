---
library_name: transformers
license: other
datasets:
- Locutusque/Collective-Evol-Instruct-v0.1
language:
- en
base_model:
- tiiuae/Falcon3-7B-Base
pipeline_tag: text-generation
---

# Model Card for Model ID

<!-- Provide a quick summary of what the model is/does. -->

Full model card coming soon. Long story short, the curation method for the dataset used in the training of this language model combines methods from Evol instruct and Amplify instruct. The pipeline takes in a single instruction and turns it into a complex multi turn conversation. The resulting dataset yields very good results. It contains around 1.3k examples.

The full model card will be written and the dataset will be published once other models are finished training and evals are complete.

## Currently finished evals

|              Tasks              |Version|Filter|n-shot| Metric |   |Value |   |Stderr|
|---------------------------------|------:|------|-----:|--------|---|-----:|---|-----:|
|agieval_nous                     |      0|none  |      |acc_norm|↑  |0.4266|±  |0.0095|
| - agieval_aqua_rat              |      1|none  |     0|acc     |↑  |0.3268|±  |0.0295|
|                                 |       |none  |     0|acc_norm|↑  |0.3150|±  |0.0292|
| - agieval_logiqa_en             |      1|none  |     0|acc     |↑  |0.3825|±  |0.0191|
|                                 |       |none  |     0|acc_norm|↑  |0.3856|±  |0.0191|
| - agieval_lsat_ar               |      1|none  |     0|acc     |↑  |0.2652|±  |0.0292|
|                                 |       |none  |     0|acc_norm|↑  |0.2348|±  |0.0280|
| - agieval_lsat_lr               |      1|none  |     0|acc     |↑  |0.4667|±  |0.0221|
|                                 |       |none  |     0|acc_norm|↑  |0.4294|±  |0.0219|
| - agieval_lsat_rc               |      1|none  |     0|acc     |↑  |0.5911|±  |0.0300|
|                                 |       |none  |     0|acc_norm|↑  |0.5465|±  |0.0304|
| - agieval_sat_en                |      1|none  |     0|acc     |↑  |0.7670|±  |0.0295|
|                                 |       |none  |     0|acc_norm|↑  |0.7282|±  |0.0311|
| - agieval_sat_en_without_passage|      1|none  |     0|acc     |↑  |0.4806|±  |0.0349|
|                                 |       |none  |     0|acc_norm|↑  |0.4320|±  |0.0346|
| - agieval_sat_math              |      1|none  |     0|acc     |↑  |0.5091|±  |0.0338|
|                                 |       |none  |     0|acc_norm|↑  |0.4364|±  |0.0335|

**agieval average acc:** 0.4736

|     Tasks     |Version|     Filter     |n-shot|  Metric   |   |Value |   |Stderr|
|---------------|------:|----------------|-----:|-----------|---|-----:|---|-----:|
|gsm8k_cot_llama|      3|flexible-extract|     8|exact_match|↑  |0.8249|±  |0.0105|
|               |       |strict-match    |     8|exact_match|↑  |0.8241|±  |0.0105|

## Model Details

### Model Description

<!-- Provide a longer summary of what this model is. -->

This is the model card of a 🤗 transformers model that has been pushed on the Hub. This model card has been automatically generated.

- **Developed by:** [More Information Needed]
- **Funded by [optional]:** [More Information Needed]
- **Shared by [optional]:** [More Information Needed]
- **Model type:** [More Information Needed]
- **Language(s) (NLP):** [More Information Needed]
- **License:** [More Information Needed]
- **Finetuned from model [optional]:** [More Information Needed]

### Model Sources [optional]

<!-- Provide the basic links for the model. -->

- **Repository:** [More Information Needed]
- **Paper [optional]:** [More Information Needed]
- **Demo [optional]:** [More Information Needed]

## Uses

<!-- Address questions around how the model is intended to be used, including the foreseeable users of the model and those affected by the model. -->

### Direct Use

<!-- This section is for the model use without fine-tuning or plugging into a larger ecosystem/app. -->

[More Information Needed]

### Downstream Use [optional]

<!-- This section is for the model use when fine-tuned for a task, or when plugged into a larger ecosystem/app -->

[More Information Needed]

### Out-of-Scope Use

<!-- This section addresses misuse, malicious use, and uses that the model will not work well for. -->

[More Information Needed]

## Bias, Risks, and Limitations

<!-- This section is meant to convey both technical and sociotechnical limitations. -->

[More Information Needed]

### Recommendations

<!-- This section is meant to convey recommendations with respect to the bias, risk, and technical limitations. -->

Users (both direct and downstream) should be made aware of the risks, biases and limitations of the model. More information needed for further recommendations.

## How to Get Started with the Model

Use the code below to get started with the model.

[More Information Needed]

## Training Details

### Training Data

<!-- This should link to a Dataset Card, perhaps with a short stub of information on what the training data is all about as well as documentation related to data pre-processing or additional filtering. -->

[More Information Needed]

### Training Procedure

<!-- This relates heavily to the Technical Specifications. Content here should link to that section when it is relevant to the training procedure. -->

#### Preprocessing [optional]

[More Information Needed]


#### Training Hyperparameters

- **Training regime:** [More Information Needed] <!--fp32, fp16 mixed precision, bf16 mixed precision, bf16 non-mixed precision, fp16 non-mixed precision, fp8 mixed precision -->

#### Speeds, Sizes, Times [optional]

<!-- This section provides information about throughput, start/end time, checkpoint size if relevant, etc. -->

[More Information Needed]

## Evaluation

<!-- This section describes the evaluation protocols and provides the results. -->

### Testing Data, Factors & Metrics

#### Testing Data

<!-- This should link to a Dataset Card if possible. -->

[More Information Needed]

#### Factors

<!-- These are the things the evaluation is disaggregating by, e.g., subpopulations or domains. -->

[More Information Needed]

#### Metrics

<!-- These are the evaluation metrics being used, ideally with a description of why. -->

[More Information Needed]

### Results

[More Information Needed]

#### Summary



## Model Examination [optional]

<!-- Relevant interpretability work for the model goes here -->

[More Information Needed]

## Environmental Impact

<!-- Total emissions (in grams of CO2eq) and additional considerations, such as electricity usage, go here. Edit the suggested text below accordingly -->

Carbon emissions can be estimated using the [Machine Learning Impact calculator](https://mlco2.github.io/impact#compute) presented in [Lacoste et al. (2019)](https://arxiv.org/abs/1910.09700).

- **Hardware Type:** [More Information Needed]
- **Hours used:** [More Information Needed]
- **Cloud Provider:** [More Information Needed]
- **Compute Region:** [More Information Needed]
- **Carbon Emitted:** [More Information Needed]

## Technical Specifications [optional]

### Model Architecture and Objective

[More Information Needed]

### Compute Infrastructure

[More Information Needed]

#### Hardware

[More Information Needed]

#### Software

[More Information Needed]

## Citation [optional]

<!-- If there is a paper or blog post introducing the model, the APA and Bibtex information for that should go in this section. -->

**BibTeX:**

[More Information Needed]

**APA:**

[More Information Needed]

## Glossary [optional]

<!-- If relevant, include terms and calculations in this section that can help readers understand the model or model card. -->

[More Information Needed]

## More Information [optional]

[More Information Needed]

## Model Card Authors [optional]

[More Information Needed]

## Model Card Contact

[More Information Needed]