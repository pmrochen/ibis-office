#!/usr/bin/env python3
"""Mechanical checks of the Polish UI tables against the English ones.

    python3 tools/l10n-pl/check.py [--same] [--long]

Checks every file of crates/ibis-office-base/i18n/pl/ against en/:
  - the same keys in the same order (a counted key `k#other` in English is `k#few` + `k#many` in Polish);
  - no empty texts;
  - the same {placeholders} as the English text (each plural form against its English form);
  - the same number of `&X` access-key marks, the same leading/trailing blanks, the same trailing "…" / ":" ;
  - `access.*`: a single ASCII letter or digit;
  - balanced Polish quotes („ ”) and no straight double quotes where English has none.
--same lists texts identical to English (for untranslated-ok.tsv), --long lists texts more than
1.6 times the English length (for the overflow review). Exit status 1 when a check fails.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
I18N = os.path.join(ROOT, 'crates', 'ibis-office-base', 'i18n')
PLURAL = re.compile(r'^(.*)#(zero|one|two|few|many|other)$')
PLACEHOLDER = re.compile(r'\{[A-Za-z_][A-Za-z0-9_]*\}')
MARKUP = re.compile(r'&(?=[A-Za-z0-9])')  # `&X` marks an access key; "A & B" is plain text
LITERAL_AMPERSAND = {'docx.picture-panel.black-and-white'}  # "B&W": a plain ampersand, not markup


def read(path):
    rows = []
    with open(path, encoding='utf-8') as f:
        for n, line in enumerate(f, 1):
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            if '\t' not in line:
                rows.append((n, line, None))
                continue
            key, text = line.split('\t', 1)
            rows.append((n, key, text))
    return rows


def expected_keys(en_rows):
    """[(pl key, en text)] in the English order."""
    out = []
    for _, key, text in en_rows:
        m = PLURAL.match(key)
        if m and m.group(2) == 'other':
            out.append((m.group(1) + '#few', text))
            out.append((m.group(1) + '#many', text))
        else:
            out.append((key, text))
    return out


def main():
    show_same = '--same' in sys.argv
    show_long = '--long' in sys.argv
    errors = 0
    same, long_ = [], []
    files = sorted(f for f in os.listdir(os.path.join(I18N, 'en')) if f.endswith('.tsv'))
    for name in files:
        en_path = os.path.join(I18N, 'en', name)
        pl_path = os.path.join(I18N, 'pl', name)
        if not os.path.exists(pl_path):
            print(f'{name}: missing')
            errors += 1
            continue
        en_rows = read(en_path)
        pl_rows = read(pl_path)

        def err(n, msg):
            nonlocal errors
            errors += 1
            print(f'pl/{name}:{n}: {msg}')

        for n, key, text in pl_rows:
            if text is None:
                err(n, f'no tab: {key!r}')
        want = expected_keys(en_rows)
        got = [(n, k, t) for n, k, t in pl_rows if t is not None]
        want_keys = [k for k, _ in want]
        got_keys = [k for _, k, _ in got]
        if want_keys != got_keys:
            missing = [k for k in want_keys if k not in set(got_keys)]
            extra = [k for k in got_keys if k not in set(want_keys)]
            for k in missing:
                err(0, f'missing key {k}')
            for k in extra:
                err(0, f'unexpected key {k}')
            if not missing and not extra:
                for i, (a, b) in enumerate(zip(want_keys, got_keys)):
                    if a != b:
                        err(got[i][0], f'order: expected {a}, found {b}')
                        break
        en_text = dict(want)
        for n, key, text in got:
            if key not in en_text:
                continue
            en = en_text[key]
            if text.strip() == '' and en.strip() != '':
                err(n, f'{key}: empty')
                continue
            if key.startswith('access.'):
                if not re.fullmatch(r'[A-Za-z0-9]', text):
                    err(n, f'{key}: access key must be one ASCII letter or digit, is {text!r}')
                continue
            if sorted(PLACEHOLDER.findall(en)) != sorted(PLACEHOLDER.findall(text)):
                err(n, f'{key}: placeholders {sorted(set(PLACEHOLDER.findall(en)))} -> {sorted(set(PLACEHOLDER.findall(text)))}')
            if key not in LITERAL_AMPERSAND and len(MARKUP.findall(en)) != len(MARKUP.findall(text)):
                err(n, f'{key}: "&" access-key markup differs')
            if (en[:1].isspace(), en[-1:].isspace()) != (text[:1].isspace(), text[-1:].isspace()):
                err(n, f'{key}: leading/trailing blank differs')
            for end in ('…', ':'):
                if en.endswith(end) != text.endswith(end) and not en.endswith('...'):
                    err(n, f'{key}: ending "{end}" differs')
            if text.count('„') != text.count('”'):
                err(n, f'{key}: unbalanced „ ”')
            if '"' in text and '"' not in en:
                err(n, f'{key}: straight double quote')
            if text == en:
                same.append(f'{name}\t{key}\t{text}')
            if len(en) >= 4 and len(text) > 1.6 * len(en) and len(text) - len(en) > 8:
                long_.append(f'{len(text) / len(en):.2f}\t{name}\t{key}\t{en}\t{text}')
    if show_same:
        print('\n'.join(same))
    if show_long:
        print('\n'.join(sorted(long_, reverse=True)))
    print(f'{errors} problem(s)', file=sys.stderr)
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
