# DQVCH — Data Quality Vocabulary for Cultural Heritage

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![W3C DQV](https://img.shields.io/badge/based%20on-W3C%20DQV-005A9C.svg)](https://www.w3.org/TR/vocab-dqv/)

A vocabulary of data quality dimensions for descriptive information about cultural
heritage objects, modelled using [W3C DQV](https://www.w3.org/TR/vocab-dqv/).

## Anonymised review version

This is an anonymised copy prepared for double-blind peer review.
Authorship, citation and archive metadata have been withheld, and the vocabulary
namespace has been replaced by the reserved documentation domain `example.org`,
so vocabulary URIs do not dereference in this version.
The permanent namespace and the full metadata will be restored upon publication.

## Contents

| Path | Description |
| --- | --- |
| [`dqvch.ttl`](dqvch.ttl) | The vocabulary in Turtle syntax |
| [`docs/index.html`](docs/index.html) | Human-readable rendering, generated with [Widoco](https://github.com/dgarijo/Widoco), self-contained |
| [`config.properties`](config.properties) | Widoco configuration used to generate the rendering |
| [`fix_source_links.py`](fix_source_links.py) | Post-processing step that turns provenance references into outbound links |

## Reading the vocabulary

Open [`docs/index.html`](docs/index.html) in a browser to browse the vocabulary without
any additional tooling.
The file is self-contained: all sections are embedded, so it renders correctly when
opened directly from disk.
It lists every dimension with its label, definition and examples, together with the
prior works each dimension was derived from, expressed with W3C PROV-O predicates
(`prov:hadPrimarySource`, `prov:wasDerivedFrom`, `prov:wasInfluencedBy`).

The Turtle file remains the authoritative, machine-readable form.

## License

The vocabulary is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
