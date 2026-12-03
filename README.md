# Tantravaṭadhānikā of Abhinavagupta: the 1918 Kashmir Series print, transcribed letter by letter from the page images

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

> *These editions are dedicated to Śiva and Śakti, who answered me in a time of need when all I had to offer was a plea for help. To the sages who first taught these words, the gurus who passed them on, the scribes who copied them leaf by leaf, and the families, temples and libraries who kept them safe over the centuries, so that we may read them today. And to my family, who gave me the time and space to do this work.*
>
> *May all who read them find the same grace.*

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the Tantravaṭadhānikā of Abhinavagupta, as printed in Kashmir Series of Texts and Studies XXIV (Srinagar, printed at Bombay, 1918), edited by Mukunda Rāma Śāstrī (1860-1921, per the Deutsche Nationalbibliothek authority record GND 1130592227; the title page spells the name Mukund Rām Shāstrī). The print is in the public domain.

It records what is printed: misprints are kept and marked *sic* with the expected form; the editor's nine footnotes (readings of manuscripts he calls क० पु० and ख० पु०, "the Ka and Kha manuscripts", and one note on the author's identity) are kept in `established/text.json`. It is not a translation and not a critical edition (a critical edition exists: Francesco Sferra, "La Tantravaṭadhānikā di Abhinavagupta", in R. Torella (ed.), *Le Parole e i Marmi: studi in onore di Raniero Gnoli*, Serie Orientale Roma XCII, Rome 2001; its readings are not used here).

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`).

## Files
- `release/`: the established text in Devanagari and IAST (plain text, one unit per line). Hyphens: the released text contains none.
- `established/text.json`: every unit with its scan page, printed page, āhnika, notes, *sic* flags, footnotes and the decisions that settled it.
- `passA/`, `passB/`: the two independent transcriptions, each with its method and page crops.
- `compare/`: the machine comparison (`differences.tsv`, `boundaries.tsv`), every difference settled from the page (`decisions.tsv`, crops), the conventions (`CONVENTIONS.md`), a pointer check (`CROSSCHECK.md`, crops in `compare/crops_pointer/`), and the scripts (`compare/tools/`).
- `source/SHA256.txt`: the fingerprint of the scan used (Internet Archive scan SP_4070, binding KSTS XIX, XX and XXIV). The scan itself is not stored here.

## How to check any unit yourself
1. Download the scan from the Internet Archive and compare its SHA-256 with `source/SHA256.txt`.
2. Look up the unit in `established/text.json`; open the scan page given in `scan_page` and read it against our text.
3. To rebuild from the two passes, run from the repository root, in order: `python3 compare/diff_passes.py`, `python3 compare/tools/establish.py`, `python3 compare/tools/apply_crosscheck.py`, `python3 compare/tools/export_text.py`.

## Limits
- Both passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural: an outside human proofreader is the condition for version 1.0.
- **The scan used is low resolution (about 96 pixels per inch); we have not found a better one.** Letters that look alike in this type (व/ब, the प्त ligature and स) were decided by comparison with certain letters on the same page; the decisions and crops are in `compare/`. A better scan or the printed volume would settle them more firmly.
- Scan page 90, after the work's closing line, holds three numbered stanzas that cannot be read in this scan. Their author is not identified (in KSTS XX the editor's three closing verses stand in the same place, signed तिलकम्); they are not transcribed.
- A machine OCR comparison (Surya, an open-source OCR program) was used only to point to unexpected letters, which were then re-read on the page; see `CHANGELOG.md`.
- Third-party e-text readings are not reproduced.

## Report a correction
Give the unit number (or āhnika and verse) and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1918 print itself is public domain.

**How to credit** (the attribution requested under CC BY 4.0): "Transcription: Cory Svensson, Akṣara Editions (https://github.com/CorySvensson/tantravatadhanika-1918), CC BY 4.0". How to cite in scholarship: `CITATION.cff`.
