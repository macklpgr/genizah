# Putting the Cairo Genizah back together

**Mack Grenfell and Wilhelm Klopp** · Equal contributors · 2 January 2027 · v0.8.1

[Explore the register](https://mackgrenfell.com/genizah) · [Download CSV](https://raw.githubusercontent.com/macklpgr/genizah/v0.8.1/register.csv) · [Read the JSON](register.json) · [Suggest a correction](https://github.com/macklpgr/genizah/issues)

A physician in Fusṭāṭ was accused of taking timber. In one proposed reconstruction, the men’s names survive in Cambridge and their fathers’ names in Oxford. Two words break in the middle. Try [putting the lines back together](https://mackgrenfell.com/genizah) or compare [Cambridge](https://geniza.princeton.edu/en/documents/7600/) with [Oxford](https://geniza.princeton.edu/en/documents/2473/).

This release contains **625 proposed pairs** connecting **1,177 catalogue records in 556 groups**. The smallest set of links connecting each group contains 621 edges in total. A link can be part of a torn sheet, a shared leaf with missing material or a page sequence within a book. Some pairs add to groups already identified by other researchers. We make no blanket claim of priority or external confirmation.

Version 0.8.1 credits earlier readings of R1030 and R978. Version 0.8 added 71 proposals. In [R1231](https://mackgrenfell.com/genizah#R1231), two dots on a torn tip sit just below a letter in Balaam’s name. Six proposed joins now connect seven pieces of that manuscript. Earlier versions withdrew three pairs from a printed book and two already grouped in transcription records. The [change log](CHANGELOG.md) gives the reasons, and `register.json` keeps withdrawn pairs in a separate list.

## How sure are we?

Wilhelm Klopp’s team put 46 of these pairs through a stricter retest. In most checks two AI readers fixed a placement from one face, predicted words on the other and measured the fit. Two working placements remain strong, R241 and R252. We mark 42 open cases and two incomplete tests as unconfirmed. A reading may still work even when the evidence does not establish that two pieces came from the same sheet. For example, another copy of Psalm 59 shares six line breaks with R167. The `retest` list in `register.json` gives every result. The 46 were chosen by hand.

In a separate draw of 20 pairs from v0.2, readers could test 15. Eleven passed the original rule, two on the front alone. The team then revised the rule to accept two positive votes. That brought the number judged likely to 14. W344 appears to show two sheets nested in a book, as the proposed page order suggests. The five untested pairs lacked photographs for this exercise. See `reader_check` for the original decisions and the later reassessment. Neither test gives an error rate for the register.

In another exercise two AI readers from Wilhelm Klopp’s team independently supported the same 21 proposals. They saw the face used in each reading, with the shelfmarks and our interpretations hidden. The controls were easy to distinguish. Some placements still show narrow overlaps. We list these results separately in `reader_check.outside_sample.two_positive_readings`. R663 is the latest addition. We retain the historical reader votes for R868 even though an earlier record prompted its withdrawal.

In a separate blind review of 245 research candidates, including unpublished material, an AI reader supported 216, left 26 unconfirmed and could not decide on three. The reader accepted 27 of 36 recorded pairs and none of 65 constructed alternatives. For 22 unconfirmed pairs, a shelfmark covered several leaves. Checking the other leaves supported 20 placements. W286 and W312, like W344, concern page order or nesting. R312 remains unconfirmed. The readings of R518 and R592 were inconclusive. We keep this exercise separate from the stricter retest above.

A reviewer repeating S220 reported seeing an earlier discussion of the match. We excluded that repeat and had 19 cases reviewed afresh in isolated sessions. All 19 received positive readings. We retain a separate objection about the gap in R755.

## Working papers

1. [Testing proposed joins in the Cairo Genizah](papers/methods.pdf) explains what we count and what the blind test measured.
2. [A timber dispute in Fusṭāṭ in 1231](papers/timber.pdf) presents four readings across the proposed break and tests a competing explanation.
3. [Page turns in three multilingual Torah manuscripts](papers/torah.pdf) examines Genesis, Exodus and Leviticus, including a proposed correction to the location of Pharaoh’s dream.

All three are AI-assisted working papers awaiting specialist review. Each PDF has an editable HTML source in the same folder. Print at A4 with browser headers and footers disabled.

## Reading the data

Each row gives a stable project ID, title, two shelfmarks, links to the holding library or catalogue, an evidence note, a broad subject, two National Library of Israel record identifiers, the initial proposal credit and both project creators. Treat the 18-digit record identifiers as **text** when importing the CSV. Spreadsheet number formats can silently round them. A and B follow the displayed order, independent of reading direction. The proposal field records who first suggested the association within this project. It does not describe all the people who worked on a case or earlier scholarly priority.

We took two snapshots on 28 December 2026, with 141 pairs at 14:14 UTC and 110 more at 22:37 UTC. We added nine from a snapshot on 29 December at 17:36 UTC and 13 more on 30 December at 11:31 UTC. Another 25 followed by 16:35 UTC that day. Two more brought the public register to 300 at the close of the search at 18:22 UTC. On 31 December at 17:29 UTC we added 256 proposals and withdrew two. The latest snapshot dates to 1 January 2027 at 01:23 UTC. We left out one contribution pending clearance and one pair whose paper overlap needs a physical check. Our AI-assisted search used machine transcriptions and public catalogues, then compared photographs and alternative explanations. The register is a selection, with no fixed sampling probability. We have not distributed any scans, bulk transcriptions, access credentials or private research correspondence.

## Checking the results

Run `python3 verify.py` with Python 3.9 or later to compare the two formats, validate identifiers and recompute the graph and aggregate blind-test statistics. The separate [blind test](blind-test.json) used 300 recorded physical joins and 300 constructed alternatives. The reviewer accepted 41 known joins and none of the constructed alternatives. It abstained on 539 pairs. A second reviewer, tested separately on 160 pairs, accepted 38 of 80 recorded joins and one of 80 constructed alternatives. The verification script covers the original 600-pair benchmark. These counts measure the reviewers on selected sets. They do not give the error rate of the published register. The sealed inputs are excluded, so the script does not rerun the decisions.

## Citation and corrections

Grenfell, Mack and Wilhelm Klopp (2027). *Putting the Cairo Genizah back together*. [Version 0.8.1](https://github.com/macklpgr/genizah/releases/tag/v0.8.1). The [Zenodo archive](https://doi.org/10.5281/zenodo.25730895) is updated separately. Check the version number before citing an archive DOI.

Please include the case ID and both shelfmarks in an issue, with a reference or observable reason for the correction. Cite the version you used. A later release may amend or withdraw a case, with the reason recorded in [the change log](CHANGELOG.md).

See [sources and credits](SOURCES.md) and [licence](LICENSE.md). CC BY-NC 4.0 applies to original contributions only.
