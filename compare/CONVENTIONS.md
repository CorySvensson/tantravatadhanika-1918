# Comparison conventions (KSTS XXIV, Tantravaṭadhānikā)

Decisions are taken from the page images of `source/scan.pdf` only. Each reading decision is a row of `compare/decisions.tsv` with its crops in `compare/crops/`.

## Reading what the page shows

- The scan is about 96 ppi. Crops are rendered at 300 dpi (`pdftoppm -r 300 -x -y -W -H`) for convenience only; they add no detail.
- A doubtful letter is decided by comparing it with letters whose identity is certain from the same page (or, where the page has none, the facing page), not by what the Sanskrit should be. (The model that transcribed may still carry an expectation of the text; that is why version 1.0 needs an outside human proofreader.)
- व/ब: in this type ब has an inner diagonal that cuts its counter into an upper-right wedge and a small lower-left hole; व has one wide undivided oval counter. `compare/tools/counter_ascii.py` and `compare/tools/counter_holes.py` print the counter shapes from the crops.
- A misprint is kept as printed and marked sic in the unit notes; the expected form is given in the note only.

## Unit divisions

- **Invocation.** The invocation `श्रीसंविद्वपुषे शंकराय नमः` (scan p. 80) is printed in small type on its own centred line, without a daṇḍa, above `अथ` and the large-type title. A line set apart in its own type and position is its own unit: the invocation is one unit, and the title block (`अथ`, title, ornament rule, author line) is the next unit. Pass A's division is followed (pass B joined the invocation to the title).
- **End of the text.** The work ends with the closing line `समाप्ता चेयं तन्त्रवटधानिका ॥` (scan p. 89), which is its own unit after the colophon of the third āhnika. Nothing after it is part of the text.

## Scan p. 90 (excluded)

Scan p. 90 follows the closing line. It carries a running head with a page number, then 12 lines: 3 stanzas of 4 lines each (odd lines flush, even lines indented), numbered ॥ १ ॥, ॥ २ ॥, ॥ ३ ॥, and a tailpiece ornament below. The page is blurred in this scan and the stanzas are illegible. They are the closing stanzas set after the end of the work (editor's or series' verses, with their own numbering), so, as in the companion repositories of KSTS XIX and XX, they are not part of the text and are excluded. Pass A's placeholder unit `[?]` for this page is dropped (d009). A legible copy of the page would be needed to transcribe them separately.

## Footnotes

- Footnotes are kept with the unit they attach to, with the printed marker (`१` for a numbered note, `पं० N` for the line-referenced variant notes).
- Hyphens at line ends inside a footnote are line-break hyphens and are removed, joining the word (`उप-|न्यस्त` -> `उपन्यस्त`).
- Quotation marks are recorded as printed (curly ‘ ’).
