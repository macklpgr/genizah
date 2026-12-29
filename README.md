# Putting the Cairo Genizah back together

**Mack Grenfell and Wilhelm Klopp** · Equal contributors · 29 December 2026 · v0.2

[Explore the register](https://mackgrenfell.com/genizah) · [Download CSV](https://raw.githubusercontent.com/macklpgr/genizah/v0.2/register.csv) · [Read the JSON](register.json) · [Suggest a correction](https://github.com/macklpgr/genizah/issues)

A physician in Fusṭāṭ was accused of taking timber. In one proposed reconstruction, the men’s names survive in Cambridge and their fathers’ names in Oxford. Two words break in the middle. Try [putting the lines back together](https://mackgrenfell.com/genizah) or compare [Cambridge](https://geniza.princeton.edu/en/documents/7600/) with [Oxford](https://geniza.princeton.edu/en/documents/2473/).

This release contains **251 proposed pairs** connecting **466 catalogue records in 218 groups**. The smallest set of links connecting each group contains 248 edges in total. A link can be part of a torn sheet, a shared leaf with missing material or a page sequence within a book. Some pairs add to groups already identified by other researchers. We make no blanket claim of priority or external confirmation.

Version 0.2 adds 110 pairs. Version 0.1.1 withdrew three that join pieces of a printed page. The [change log](CHANGELOG.md) gives the reasons, and `register.json` keeps withdrawn pairs in a separate list.

## How sure are we?

Wilhelm Klopp’s team put 46 of these pairs through a stricter retest. In most checks two AI readers fixed a placement from one face, predicted words on the other and measured the fit. Five results were strong and 13 probable. The other 28 did not meet the test, which leaves them unproven rather than rejected. Their notes say so, and the `retest` list in `register.json` gives every result. The remaining 205 pairs have not been through it. The 46 were chosen by hand, so the result is not an error rate for the register.

## Working papers

1. [Testing proposed joins in the Cairo Genizah](papers/methods.pdf) explains what we count and what the blind test measured.
2. [A timber dispute in Fusṭāṭ in 1231](papers/timber.pdf) presents four readings across the proposed break and tests a competing explanation.
3. [Page turns in three multilingual Torah manuscripts](papers/torah.pdf) examines Genesis, Exodus and Leviticus, including a proposed correction to the location of Pharaoh’s dream.

All three are AI-assisted working papers awaiting specialist review. Each PDF has an editable HTML source in the same folder. Print at A4 with browser headers and footers disabled.

## Reading the data

Each row gives a stable project ID, title, two shelfmarks, links to the holding library or catalogue, an evidence note, a broad subject, two National Library of Israel record identifiers, the initial proposal credit and both project creators. Treat the 18-digit record identifiers as **text** when importing the CSV. Spreadsheet number formats can silently round them. A and B follow the displayed order, independent of reading direction. The proposal field records who first suggested the association within this project. It does not describe all the people who worked on a case or earlier scholarly priority.

The first 141 pairs come from a snapshot taken on 28 December 2026 at 14:14 UTC, and the 110 new ones from a second snapshot at 22:37 UTC. We left out one contribution pending clearance and one pair whose paper overlap needs a physical check. Our AI-assisted search used machine transcriptions and public catalogues, then compared photographs and alternative explanations. The register is a selection, with no fixed sampling probability. We have not distributed any scans, bulk transcriptions, access credentials or private research correspondence.

## Checking the results

Run `python3 verify.py` with Python 3.9 or later to compare the two formats, validate identifiers and recompute the graph and aggregate blind-test statistics. The separate [blind test](blind-test.json) used 300 recorded physical joins and 300 constructed alternatives. The reviewer accepted 41 known joins and none of the constructed alternatives. It abstained on 539 pairs. These counts measure one reviewer on a selected set. They do not give the error rate of the published register. The sealed inputs are excluded, so the script does not rerun the decisions.

## Citation and corrections

Grenfell, Mack and Wilhelm Klopp (2026). *Putting the Cairo Genizah back together*. Version 0.2. [doi.org/10.5281/zenodo.25730895](https://doi.org/10.5281/zenodo.25730895). That DOI always leads to the latest archived version. Each version also has its own.

Please include the case ID and both shelfmarks in an issue, with a reference or observable reason for the correction. Cite the version you used. A later release may amend or withdraw a case, with the reason recorded in [the change log](CHANGELOG.md).

See [sources and credits](SOURCES.md) and [licence](LICENSE.md). CC BY-NC 4.0 applies to original contributions only.
