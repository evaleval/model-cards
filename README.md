# Model Cards

This repository holds a pipeline that automatically creates machine-readable model cards for language models on the Hugging Face Hub, and the cards that we generated with it. For each model, the pipeline fetches the metadata, the configuration file and the README of its repository. From these it fills in a card with a fixed set of fields, such as the license, the architecture, the context length and the training data. Code copies most of the fields, and a language model reads the README for the rest, where each of its answers is checked against the passage it points to. Every card is stored with its sources and a record of where each value comes from.

Of the 29 fields of a card, code fills 24 without the help of a language model. It copies or works out 21 of them from the repository's record on the Hub and from its `config.json`, and it takes the identifiers of the model and its developer from the [EvalEval entity registry](https://huggingface.co/datasets/evaleval/entity-registry-data). The other five fields (languages, training data size, data cutoff, adaptations and code repository) are not copied but read from the text of the README by a language model. The model points to the passages in which a fact stands and gives a short value for each. Code then cuts the quotation from the stored README and applies the checks that [the reading instructions](schema/reading-instructions-v2.md) list for each field. A value that fails a check stays off the card and is kept in the evidence with the reason.

<p align="center">
  <img src="figures/pipeline.png" width="560" alt="Hand-drawn sketch of six steps joined by arrows. Source identification gives a list of sources such as the README and a paper. A language model reads the sources and extracts the quotes it wants to use for the card. The quotes are checked, and the card is composed with them.">
</p>
<p align="center"><em>The sketch shows the path of the five fields that a language model reads, from the sources to the card.</em></p>

The [cards/main](cards/main/) folder contains 3,837 cards, built on 15 December 2026 with version 2.1 of the schema. They cover the language models that the registry lists with a repository on the Hub. These are the models whose task label in the registry stands for text output, such as `text-generation` or `image-text-to-text`. Where the registry has no task label for a model, the label on the Hub decides, and where the Hub has none either, the model class in `config.json` has to be one that generates text. Of these, a model has a card if it is not a quantized copy of another model and its repository could be fetched. No person has reviewed the cards yet, and they are not official documentation from the model developers.

A card repeats what the repository and its developers state, and the pipeline does not judge whether a statement is true. One reading of a README can miss a fact, so an empty field does not prove that the README says nothing about it.

## What a card folder holds

Each card is a folder under `cards/main/`, named `<organization>__<model>` after the repository of the model on the Hub.

| File | Content |
|---|---|
| `card.json` | The 29 card fields and 3 record fields, valid against `schema/model-card-v2.1.schema.json`. |
| `evidence.json` | For each field its source, which is the key of the record it was copied from or the quotation with its lines in the README, and for each empty field the reason. It also lists the answers that failed a check, every document with its address, the time it was fetched and its hash, and the run. |
| `sources/` | The documents as fetched: the Hub record, `config.json`, the README, the registry manifest, the record of a base model that a rule compared with, and the text of a paper that is on the card (see [NOTICE.md](NOTICE.md)). |
| `calls/` | The request to the reading model and its reply, whole. |

<p align="center">
  <img src="figures/evidence-entry.png" width="720" alt="One entry of an evidence file, for the field training_context.adaptations. It names the document README.md, the passage with its lines 16 to 17, the quotation, the value instruction-tuned and aligned, and a link to those lines of the README on Hugging Face.">
</p>
<p align="center"><em>The picture shows the entry of <code>training_context.adaptations</code> in the <a href="cards/main/ibm-granite__granite-3.1-8b-instruct/evidence.json">evidence of ibm-granite/granite-3.1-8b-instruct</a>, with the quotation, its lines in the README and the value.</em></p>

Next to the cards, `index.csv` lists every card with its developer, the kind of organization, the task, the license and the release date. It also gives the number of filled fields, the number of words in the README, the downloads and the number of models with the same README text. Its column `seen_before_the_freeze` says whether the README of a model, or a README with mostly the same text, was seen while the pipeline was developed (`development`) or not (`unseen`). The file `failed.json` names the 170 models for which the build wrote no card, with the reason. The repository of 164 of them is gone or private, and the card of the other 6 does not validate against the schema. The file `paper_texts.csv` lists the papers on the cards with their license. One more model, openbmb/MiniCPM-SALA, has a card that is not published here, because its README holds a link that a secret scanner flags.

## Other approaches

The folder [`cards/other-approaches/`](cards/other-approaches/) holds cards that other approaches produced, so that they can be compared with the cards of the pipeline. Six sets come from our own comparison runs on 442 of the models that `index.csv` marks as `unseen`. They are a second run of the pipeline, a run with another reading model, and four sets in which a single request to a language model fills the whole card.

## Schema

| File | Content |
|---|---|
| [`schema/model-card-schema-v2.md`](schema/model-card-schema-v2.md) | Every field with its description and an example. |
| [`schema/model-card-v2.1.schema.json`](schema/model-card-v2.1.schema.json) | The JSON Schema that every card is checked against. |
| [`schema/reading-instructions-v2.md`](schema/reading-instructions-v2.md) | What the reading model is told for each of the five fields, and what code checks afterwards. |

## Build a card

    pip install -r requirements.txt
    export OPENROUTER_API_KEY=<your key>
    python -m modelcards build ibm-granite/granite-3.1-8b-instruct --out my-cards

The reading model is called through OpenRouter, and the cards here were read by `deepseek/deepseek-v4.1-flash-1017` at the provider `deepinfra/fp8`, which is the default. The settings `MODELCARDS_MODEL`, `MODELCARDS_PROVIDER` and `MODELCARDS_REASONING` choose another one, and `MODELCARDS_MAX_USD` sets the spending limit of one run (5 US dollars by default).

    python -m modelcards build --list models.txt --out my-cards --no-read
    python -m modelcards build --stored cards/main --out cards-again

The option `--no-read` builds cards without the reading model and needs no key, and the five fields that are read stay empty. The option `--stored` builds the cards of a folder again from the Hub record, `config.json` and README that the folder holds, and it fetches only the registry and the papers that a README names. With `--stored-replies` it also takes the replies of the reading model from that folder, so it needs no key, and every reply goes through the checks again. Without `--registry-commit` a run looks the identifiers up in the registry as it stands on that day, whereas the cards here were built with commit `a2b331e7f56ab327f1f0c3d4658d3b7283079b06` of the registry dataset. Reading a paper needs the program `pdftotext`, and the code has so far been run only on Python 3.14.

The code is the package `modelcards`, and where its comments speak of the old pipeline, they mean an earlier version, from which the modules `segment`, `names`, `web` and `llm` come.

## Tests

    python -m pytest -q

34 of the 421 tests read the text of a paper, and since these texts are not in the repository, those tests are skipped.

## Earlier version

The pipeline of September 2026 and its 426 cards are kept under the tag `september-2026`.

## Third-party documents and license

The folders with sources hold copies of documents that other people published, and [NOTICE.md](NOTICE.md) says what they are and under which terms they are here. The code, the schema and the cards are under the [MIT License](LICENSE).
