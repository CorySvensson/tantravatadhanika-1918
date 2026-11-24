# Pass A: method record

## Time and input
- Made on 2026-11-24, about 14:03 to 14:20 (local time), in one session.
- Only input: `source/scan.pdf` (92 pages, page images 800 x 1400 px JPEG, about 96 ppi native). No other edition, e-text, translation, transcription or web page was opened. No web search. Tesseract was not used (the page range was found by viewing the images).

## Tools
- `tools/render.sh 70 92 passA/pages 100` for a contact sheet of scan pp. 70-92; `tools/render.sh 79 90 passA/pages/hi 300` for reading. Each 300-dpi page was cut into overlapping horizontal strips (about 600 px high) which were viewed with the Read tool, line by line.
- Doubtful letters: `pdftoppm -r 400` or `-r 600` crops (`-x -y -W -H`), kept in `passA/crops/` (37 files; the file name gives scan page and verse). Note that the scan's native resolution is about 96 ppi, so higher-dpi crops only enlarge; they add no detail.
- Records written with `python3 tools/add_record.py passA/text.json` (via a small local helper in the git-ignored scratch folder that only maps short keys to the record fields). Committed every 5 units (some commits hold fewer units where a page or āhnika ended) with the fixed public identity.

## Extent
- Scan pp. 70-79 viewed on the contact sheet: the Tantravaṭadhānikā does not start there (p. 79 is blank). The text runs on scan pp. 80-90 (printed pp. 1-11; p. 1, 5 and 7 carry no printed page number, being āhnika openings, and are inferred from the sequence). Scan pp. 91-92 are blank.
- Every page 80-90 was opened and read in full.

## Units (109)
- 99 numbered verses: āhnika 1 vv. 1-37, āhnika 2 vv. 1-19, āhnika 3 vv. 1-43.
- 4 headings (title block, prathama-, dvitīya-, tṛtīya-āhnika headings), 4 colophons (three āhnika colophons and the closing line 'समाप्ता चेयं तन्त्रवटधानिका ॥'), 2 'other': the invocation line above the title (unit 1) and a placeholder for scan p. 90 (unit 109).
- Unit 109: scan p. 90 (printed p. 11) has three stanzas numbered १-३ in a different layout (four lines each, even lines indented), after the closing line and before an end ornament. The scan of this page is blurred beyond reading; nothing was transcribed. They are probably closing verses (not the root text) but this could not be confirmed. Needs a better scan or a human check.

## Left out
- Running heads (title / author line and page numbers) and the printer's signature mark '२' at the foot of scan p. 88 (noted in unit 97). No editor's preface, benedictory or series verses appear on scan pp. 80-89; scan p. 90 is handled as above.

## Conventions
- Verse halves joined with one space; ' । ' and ' ॥ n ॥ ' with single spaces as specified, even where the print sets the number tight ('॥९॥'); tight setting is recorded in notes.
- Where the printed number has no daṇḍas (vv. 3.24, 3.40, 2.2) or the closing ॥ is missing at the scan edge (1.34, 1.36, 2.5), the unit is transcribed as printed and noted.
- The printed text has a dotted lacuna in 2.13 (17 dots), transcribed as 17 full stops.
- Āhnika 3 v. 42 has only one printed line (a half-verse).
- Footnotes are keyed by the printed marker ('पं० N' = Nth verse line on the page; one numeral footnote '१' on scan p. 84). They were assigned by counting printed lines. For 3.42 the count gives line 15, not 16; the footnote is put there because its variant matches that line (noted).

## Look-alike letters (decisions)
- The font's प्त ligature closely resembles स. Read as प्त in गुप्तेन, दीप्तये (1.1), प्राप्तमृत्यौ (3.25), ज्ञप्ति (3.42), गुप्तेन (3.43), समाप्ता; alternatives recorded in 'uncertain'.
- व/ब: ब has an inner diagonal. Several words show व where ब is expected: वाह्ये (3.1), वाह्यो (3.2), वाह्यं (3.8), वाववुध्यते (3.20), संवन्धा and द्वाह्यतो (3.38). Recorded as printed, with 'sic' notes (5 units). Cases where the stroke was unclear are in 'uncertain'.
- Repha vs anusvāra vs e-sign examined in crops for पूर्वं (2.11), स्पर्शं (3.9), संजिहीर्षैत (2.12), समुत्तीर्णं (1.37).

## Totals
- Units 109 (99 verses); units with 'uncertain' entries 24 (27 entries); 'sic' notes in 5 units; editor's footnotes 9.

## Problems
- One `rm` of scratch crops was refused by the environment; the stray crop was moved to the git-ignored scratch folder instead.
- Scan p. 90 is illegible (see unit 109).
