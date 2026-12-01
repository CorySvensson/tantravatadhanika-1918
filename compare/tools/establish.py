#!/usr/bin/env python3
"""establish.py: build established/text.json from pass A's units (pass A's unit division is the adopted one, see
compare/CONVENTIONS.md) by applying every row of compare/decisions.tsv.

- dNNN rows settle reading differences (compare/differences.tsv): the passA word(s) in unit_A are replaced by the decided
  reading (A = keep, B = pass B's reading, 'other: X' = X). A deletion to an empty reading removes the unit.
- fNNN rows settle footnote differences: the footnote of unit_A whose text equals passA is replaced by the decided text.
- Footnotes are carried over from pass A's units.
Stops with an error if any difference in compare/differences.tsv has no decision row, if any decision is 'unresolved', or
if a decision cannot be applied exactly once. Finally re-checks that every differing word now carries the decided reading.
Run from the repository root. Relative paths only."""
import csv, json, os, re, sys

def die(msg):
    sys.exit('establish.py: ERROR: ' + msg)

def rows(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))

A = json.load(open('passA/text.json', encoding='utf-8'))
by_n = {r['n']: r for r in A}
diffs = {r['id']: r for r in rows('compare/differences.tsv')}
dec = {r['id']: r for r in rows('compare/decisions.tsv')}

missing = [i for i in diffs if i not in dec]
if missing:
    die('no decision for ' + ', '.join(missing))

def chosen(d):
    v = d['decision'].strip()
    if v == 'A':
        return d['passA']
    if v == 'B':
        return d['passB']
    if v.startswith('other:'):
        return v[len('other:'):].strip()
    if v.startswith('unresolved'):
        die(d['id'] + ' is unresolved')
    die(d['id'] + ': unknown decision ' + repr(v))

applied, drop = [], set()
for i, d in dec.items():
    if d['decision'].strip().startswith('unresolved'):
        die(i + ' is unresolved')
    new = chosen(d)
    n = int(d['unit_A'])
    if n not in by_n:
        die(f'{i}: unit {n} not in pass A')
    u = by_n[n]
    u.setdefault('settled', []).append(i)   # every decision taken on this unit, including those where pass A stood
    if i.startswith('d'):
        if i in diffs and (diffs[i]['passA'] != d['passA'] or diffs[i]['passB'] != d['passB']):
            die(f'{i}: decisions.tsv does not match differences.tsv')
        if new == '' and u['deva'].strip() == d['passA']:
            drop.add(n)                      # whole unit deleted
        else:
            words = u['deva'].split(' ')
            hits = [k for k, w in enumerate(words) if w == d['passA']]
            if len(hits) != 1:
                die(f'{i}: {d["passA"]!r} found {len(hits)} times in unit {n}')
            words[hits[0]] = new
            u['deva'] = ' '.join(words)
            if d['decision'].strip() != 'A' or 'sic' in d['evidence']:
                u.setdefault('notes', []).append(f'established {i}: {d["decision"].split(":")[0]} -> {new}; {d["evidence"]}')
            # drop pass-A notes/uncertainty that discussed the replaced reading (match the changed letters with context)
            if new != d['passA']:
                a, b = d['passA'], new
                p = len(os.path.commonprefix([a, b])); q = len(os.path.commonprefix([a[::-1], b[::-1]]))
                core = a[max(0, p - 2):len(a) - q + 2]
                for key in ('notes', 'uncertain'):
                    u[key] = [x for x in u.get(key, []) if x.startswith('established') or (a not in x and core not in x)]
    elif i.startswith('f'):
        fn = [f for f in u.get('footnotes', []) if f['text'] == d['passA']]
        if len(fn) != 1:
            die(f'{i}: footnote text not found exactly once in unit {n}')
        fn[0]['text'] = new
        u.setdefault('notes', []).append(f'established {i}: footnote {fn[0]["marker"]}: {d["evidence"]}')
    else:
        die('unknown decision id ' + i)
    applied.append(i)

out = [r for r in A if r['n'] not in drop]
for k, r in enumerate(out, 1):
    r['source_unit_A'] = r['n']
    r['n'] = k

# re-check: every reading difference now carries the decided reading in the established word stream
def norm(s): return ' '.join(re.sub(r'\s*([।॥])\s*', r' \1 ', s or '').split())
stream = ' '.join(norm(r['deva']) for r in out).split()
for i, d in dec.items():
    if not i.startswith('d'):
        continue
    new = chosen(d)
    if new and new not in stream:
        die(f'{i}: decided reading {new!r} not in the established text')
    if new != d['passA'] and d['passA'] in stream and d['passA'] != '[?]':
        die(f'{i}: pass-A reading {d["passA"]!r} still present')
if '[?]' in stream:
    die('placeholder [?] still present')

os.makedirs('established', exist_ok=True)
with open('established/text.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
    f.write('\n')
nf = sum(len(r.get('footnotes', [])) for r in out)
print(f'established/text.json: {len(out)} units from pass A, {len(applied)} decisions applied '
      f'({", ".join(sorted(applied))}), {nf} footnotes')
