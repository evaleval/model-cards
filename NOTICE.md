# Third-party documents

The folders `cards/*/sources`, `cards/*/calls`, `tests/reference` and `tests/stored` hold copies of documents that other people published: README files, configuration files and repository records of models on Hugging Face, tables of the EvalEval entity registry, and the text of papers on arXiv. They are here so that every value on a card can be traced to the place it comes from. Each document belongs to its authors and stays under the terms of its source. The file `evidence.json` of a card gives the address and the revision of every document that the card was built from.

The text of a paper is included only where arXiv lists the paper under a Creative Commons license. `cards/paper_texts.csv` names each paper on the cards with its license and says whether its text is included. The text was converted from the PDF and is otherwise unchanged. For a paper under arXiv's default license the text is left out, and `evidence.json` still gives its address and the SHA-256 of its PDF. The entry of such a paper in `evidence.json` still says `"in_sources": true`, because the file was in the folder when the card was built. The texts of papers that the tests read are not in the repository at all, and the tests that need them are skipped. The command `python -m modelcards papers` reads these texts from `sources`, so on this folder it stops at the first card whose paper text is left out.

If a document of yours is here and you want it removed, please open an issue.

The code, the schema and the cards are Copyright (c) 2026 EvalEval and are under the MIT License in [LICENSE](LICENSE).
