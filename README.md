# Tantravaṭadhānikā of Abhinavagupta: the 1918 Kashmir Series print, transcribed clean-room, with every step open to checking

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the Tantravaṭadhānikā of Abhinavagupta, as printed in Kashmir Series of Texts and Studies XXIV (Bombay 1918), edited by Mukund Rām Shāstrī (died 1921). The print is in the public domain.

It records what is PRINTED: misprints are kept and marked *sic* with the expected form; the editor's nine footnotes (manuscript readings and one note on the author's identity) are kept in `established/text.json`. It is not a translation and not a critical edition (a critical edition of this work exists separately; its readings are not used here).

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`).

## Files
- `release/`: the established text in Devanagari and IAST (plain text, one unit per line).
- `established/text.json`: every unit with its scan page, printed page, āhnika, notes, *sic* flags, footnotes and the decisions that settled it.
- `passA/`, `passB/`: the two independent transcriptions, each with its method and page crops.
- `compare/`: the machine comparison (`differences.tsv`, `boundaries.tsv`), every difference settled from the page (`decisions.tsv`, crops), the conventions (`CONVENTIONS.md`), a pointer check (`CROSSCHECK.md`, crops in `compare/crops_pointer/`), and the scripts (`compare/tools/`).
- `source/SHA256.txt`: the fingerprint of the scan used (Internet Archive scan SP_4070, binding KSTS XIX, XX and XXIV). The scan itself is not stored here.

## How to check any unit yourself
1. Download the scan from the Internet Archive and compare its SHA-256 with `source/SHA256.txt`.
2. Look up the unit in `established/text.json`; open the scan page given in `scan_page` and read it against our text.
3. To rebuild from the two passes, run from the repository root, in order: `python3 compare/diff_passes.py`, `python3 compare/tools/establish.py`, `python3 compare/tools/apply_crosscheck.py`, `python3 compare/tools/export_text.py`.

## Limits, stated plainly
- Both passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural: an outside human proofreader is the condition for version 1.0.
- **The only available scan is low resolution (about 96 pixels per inch).** Letters that look alike in this type (व/ब, the प्त ligature and स) were decided by comparison with certain letters on the same page; the decisions and crops are in `compare/`. A better scan or the printed volume would settle them more firmly.
- Scan page 90, after the work's closing line, holds three numbered stanzas (the editor's or the series' closing verses, as in the companion volumes) that cannot be read in this scan; they are not part of the work and are not transcribed.
- Third-party e-text readings are not reproduced.

## Report a correction
Give the unit number (or āhnika and verse) and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1918 print itself is public domain. How to cite: `CITATION.cff`.
