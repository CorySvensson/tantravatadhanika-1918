# Pointer cross-check (KSTS XXIV, Tantravaṭadhānikā)

An outside e-text of a different (critical) edition (Francesco Sferra's, on GRETIL) was compared with `established/text.json` outside this repository and used **only as a pointer** to places worth re-reading on the page. No reading was taken from it and none of its text is reproduced here. Every decision below is read from `source/scan.pdf` alone (crops at 300 dpi with `pdftoppm -r 300 -x -y -W -H`, in `compare/crops_pointer/`; the scan is about 96 ppi, so crops add no detail).

## Units re-read (letter by letter, scan page)

20 चायं (p81) · 21 प्रकाशनः (p81) · 33 विधं (p82) · 34 विध in तथाविधप्रकाशांशध्वंसः (p82) · 40 परमः (p83) · 51 स्थितो (p84) · 52 मज्ञान (p85) · 55 संघजै (p85) · 58 चक्रस्थो (p85) · 65 परम् (p86) · 69 स्फुरत् (p86) · 71 मानसं (p86) · 72 स्पर्शं (p86) · 73 विशेषकः (p86) · 76 शक्तिमा (p87) · 77 स्पृहा, and the whole word विद्या (p87) · 78 गलने (p87) · 80 स्फुरत् (p87) · 83 द्वयात्रयात् (p87) · 85 मात्र (p87) · 97 वृत्ति (p88) · 98 मुक्तो (p89) · 99 भजं (p89) · 100 पाप्मैषां (p89) · 103 पूर्व (p89).

## Result

- **CONFIRMED: 25 of 25.** The page shows exactly the established word in every case.
- **Corrections: none.** `compare/crosscheck_decisions.tsv` has no rows; `compare/tools/apply_crosscheck.py` applied 0.
- **Doubtful: none.**

Notes on the closer calls:
- 33, 34 विध: the व of विधं / तथाविध has the single undivided oval counter of the व in एवं on the same line (crops 33.png, 34.png; comparison ब in बृंहिता, 33_cmp_p082_brmhita.png; ध compared with ध्वंसः, 34_cmp_p082_dhvamsa.png).
- 72 स्पर्शं: the repha curl over श carries the inner anusvāra dot, as in the certain वीर्यं (p85, 72_cmp_p085_viryam_repha_anusvara.png); the repha of स्पर्शः in unit 73 on the same page has an empty curl. So स्पर्शं stands.
- 77 विद्या: printed as one word, द्य conjunct with a slightly detached ā-stroke, then a space before सरक्तयः (77_vidya.png); as already noted in the unit.
- 83 द्वयात्रयात्: द्व ligature, then a single त्र, as printed (83.png).
- 97 वृत्ति: व with an undivided counter, as the व of विधिना on the same line (97.png).

## Order of units 56-58 (p. 85)

The page prints, in this order, verse 14 तत्रोत्तरोत्तरावेश..., verse 15 योगिनीहृदयानन्द..., verse 16 श्रीमदाचार्यचक्रस्थो... (56-58_order_p085.png). This is the order of units 56, 57, 58 in `established/text.json`. No order difference.
