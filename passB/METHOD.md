# Pass B: method

## Input and rendering
- Only input: `source/scan.pdf`. The page images are 800 x 1400 px JPEG at about 96 ppi (checked with `pdfimages -list`).
- Pages 74-92 rendered with `tools/render.sh 74 92 passB/pages 96` (overview) and at 288 dpi into `passB/pages/hi/` (3x upsampling; no extra detail beyond the scan, but easier to inspect).
- Helpers written for this pass: `tools/stripsB.py` (cuts a page into overlapping three-line strips), `tools/cropB.py` and `tools/zoomB.py` (crop and enlarge a region for letter comparison), `tools/linesB.py` (ink-band finder), `tools/mkrecB.py` (turns a compact spec into records for `tools/add_record.py`).
- Tesseract was not used; pages were located by viewing them. Every letter was read by eye from the strips and zooms kept in `passB/crops/` (`pNN_sKK` = strips, `pNN_z_*` = zooms of doubtful letters).

## Where the text lies
- Scan p. 74-75: end of the preceding work in the volume (looked at only to locate the start).
- Scan p. 76: title page of KSTS XXIV (series name, number २४, title, author line, editor, Bombay/Nirṇayasāgara press, seal, saṃvat १९७५ / 1918). Not transcribed (front matter of the edition).
- Scan p. 77: rights notice ('काश्मीर-श्रीनगर' and a parenthetical copyright statement). Not transcribed.
- Scan p. 78: two editor/series benedictory stanzas numbered १ and २ (series front matter, legible). Not transcribed.
- Scan p. 79: blank.
- Scan p. 80-89: the work, printed pp. 1-10. Page 80 (p. 1) and p. 84 (p. 5, opening of āhnika 2) and p. 86 (p. 7, opening of āhnika 3) carry no running head/page number; other pages have running heads ('तन्त्रवटधानिका । [ N आ०' on even, author line on odd pages) which are noted but not transcribed as units.
- Scan p. 90: after the work's closing line; a page with running head (page number ११) containing six numbered closing stanzas of the editor/series in two-line indented layout, ending with an ornament. The scan of this page is heavily blurred and ILLEGIBLE at letter level; not transcribed (out of scope in any case).
- Scan p. 91-92: blank.

## Units
- 107 units: 4 headings (title block, three āhnika headings), 99 verses (āhnika 1: 1-37, āhnika 2: 1-19, āhnika 3: 1-43), 4 colophons (three āhnika colophons and the closing line 'समाप्ता चेयं तन्त्रवटधानिका ॥').
- `deva` joins the two printed half-verse lines with a single space; verse numbers are given as '॥ N ॥' with spaces even where printed close-set ('॥N॥'); the close-set or missing daṇḍas are recorded in notes. Where the number is printed bare (२.२, ३.२४, ३.४०) or the closing daṇḍa is missing (१.३४, १.३६, २.५) the deva follows the print.
- Footnotes (9) are attached to the verse containing the line the footnote refers to ('पं० N' counts printed text lines on the page; checked on pp. 80, 88). Footnote १ on p. 84 is a long editorial note attached to २.१ (marker printed above the verse).
- 2.13: the second half-line is printed as a row of dots (editor's lacuna); rendered as periods.

## Reading conventions and look-alikes
- प्त is printed with a ligature that resembles स (e.g. गुप्त, प्राप्त, समाप्ता, ज्ञप्ति); read प्त throughout and noted.
- The plain द of this type has a slanting tail that resembles a virāma; text read accordingly (e.g. यदवलोकनम्, तद्वदभेदेन).
- व/ब in conjuncts after द (द्ब/द्व) is hard at 96 ppi; recorded as uncertain where it matters (2.9, 3.26, 3.38).
- Repha with e-sign or anusvāra checked on zooms (e.g. समुत्तीर्णं, यथादर्शे, कर्मेन्द्रिय).
- No outside text consulted; readings are what the page shows, even where a different word might be expected (e.g. 3.38 संवन्धा-, 3.43 तन्त्रधानिका).

## Counts
- Uncertain entries: 12 (in 9 units). 'sic' notes: 0 (unusual forms are recorded as printed with notes/uncertain rather than declared misprints). Footnotes: 9.
