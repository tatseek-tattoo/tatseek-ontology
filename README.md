# TatSeek Ontology

**A practical vocabulary for describing real tattoo work and building more precise search.**

TatSeek separates what a tattoo depicts, how it looks, how it is made, where it
sits on the body, and which elements matter most. A wolf covering most of a piece
and a tiny wolf beside a dominant moon should not produce the same answer.

This repository publishes a developer reference to the ontology already used by
[TatSeek](https://tatseek.com/): a portable vocabulary snapshot, explanations of
its concepts and provenance rules, and guidance for constructive improvements.
It is a practical model and controlled vocabulary, not an OWL/RDF release or a
claim of a universally accepted tattoo classification.

## Start here

| File | What you can do with it |
|---|---|
| [CONCEPTS.md](CONCEPTS.md) | Understand axes, subject groups, composition, confidence and unknown values |
| [vocabulary.json](vocabulary.json) | Read published term codes and parent/child links in a portable format |
| [vocabulary.schema.json](vocabulary.schema.json) | Validate the portable file's structure with a Draft 2020-12 JSON Schema validator |
| [check_vocabulary.py](check_vocabulary.py) | Check codes, references and cycles with Python's standard library |
| [SOURCE.json](SOURCE.json) | See provenance, transformation and snapshot counts |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Suggest corrections, definitions, synonyms or integrations |

```sh
python3 check_vocabulary.py
```

Try the vocabulary in the live service:

- [Fine Line roses](https://tatseek.com/for-ai-agents/tattoos/?style=fine-line&subject=rose)
- [Scanned Realism portraits with at least 50% visual share](https://tatseek.com/for-ai-agents/tattoos/?style=realism&subject=portrait&min_share=50&min_conf=high)
- [Full current vocabulary](https://tatseek.com/for-ai-agents/vocabulary/)
- [API documentation and runnable examples](https://github.com/tatseek-tattoo/tatseek-api)

## Portable snapshot, not a replacement API

The JSON is derived from the public `/vocabulary` response checked on
**10 December 2026** (vocabulary 2.19, 292 terms on 19 axes). It retains semantic codes and links, includes valid new
subject codes even if no photos are available yet, and omits changing usage
counts, city directories and body-map advice. Scan-axis `code` becomes `slug` in
this portable export; it remains `code` in the raw API. Scalar size/detail maps
become term arrays. These transformations are recorded in SOURCE.json.

Use a compound identity such as `subject:rose` or `style:realism`: codes are
scoped to axes. The same word on two axes does not imply the same concept.
For valid current query values, refresh from the
[live vocabulary](https://tatseek.com/api/v1/vocabulary). This file describes a
dated interface, not an automatically synchronized mirror.

## Useful applications

- Build filter controls using consistent machine codes and readable labels.
- Expand subject groups without confusing them with direct annotations.
- Explain why a reference matched, including its visual importance and evidence.
- Compare tagging approaches or propose a missing concept with a reproducible case.

Visual shares and confidence are estimates. Missing annotations are not negative
evidence, and scan versions differ in coverage. Read [CONCEPTS.md](CONCEPTS.md)
before treating the vocabulary as a complete annotation standard.

## Feedback is part of the work

[Open an issue](https://github.com/tatseek-tattoo/tatseek-ontology/issues/new) for a
confusing distinction, missing term, incorrect relation, translation or research
idea. Tell us what a person would search for, which existing code falls short,
and link a public example. We welcome criticism of the model, not just additions.

This is a reference publication, not a photo dataset or permission to train
models on the catalogue. [NOTICE.md](NOTICE.md) explains scope and attribution.

[Tattoo taxonomy](https://tatseek.com/taxonomy/) ·
[Why TatSeek](https://tatseek.com/why-tatseek/) ·
[Methodology](https://tatseek.com/methodology/) ·
[Explore real work](https://tatseek.com/tattoo-catalog/)
