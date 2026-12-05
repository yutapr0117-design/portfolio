"""草案比較の文の出現を順序つきで対応させる。文意や先行詞の正否は決めない。"""
import difflib


def sentence_alignment(before, after, splitter):
    """(旧文列, 新文列, 新位置→旧位置)。等しい文も出現ごとに一度だけ対応させる。"""
    sentences = lambda text: [" ".join(s.split()) for s in splitter.split(" ".join(text.split())) if s.strip()]
    old, new = sentences(before), sentences(after)
    matching = difflib.SequenceMatcher(None, old, new, autojunk=False).get_matching_blocks()
    paired = {block.b + offset: block.a + offset for block in matching for offset in range(block.size)}
    return old, new, paired


def selftest():
    """比較道具の実際の入口を使って、重複した文の前後関係を確かめる。"""
    from measure_clause_overlap import _SENT, changed_sentences, pronoun_shift
    first = 'A licence is granted. It is irrevocable.'
    second = 'A covenant is provided. It is irrevocable.'
    old, new = {'2.1': first + ' ' + second}, {'2.1': first + ' ' + first}
    moved = {'2.1': second + ' ' + first}
    added = {'2.1': old['2.1'] + ' It is irrevocable.'}
    shifted = pronoun_shift(old, new)
    _, after, pairs = sentence_alignment(old['2.1'], added['2.1'], _SENT)
    cases = [
        ('二度目の代名詞の先行文が変わる', len(shifted) == 1 and shifted[0][3] == '直前の文が変わった'),
        ('同じ文の出現が増える', changed_sentences(old, new) == [('2.1', 'A licence is granted.')]),
        ('無変更の代名詞', pronoun_shift(old, old) == []),
        ('無変更の文', changed_sentences(old, old) == []),
        ('同文の追加を一度数える', changed_sentences(old, added) == [('2.1', 'It is irrevocable.')]),
        ('旧出現を重ねて使わない', len(pairs) == len(set(pairs.values())) == len(after) - 1),
        ('同文の削除を新設としない', changed_sentences(added, old) == []),
        ('削除後の不変の前後関係', pronoun_shift(added, old) == []),
        ('移動の候補を残す', any('移動' in row[3] for row in pronoun_shift(old, moved))),
        ('新設された条', changed_sentences({}, {'2.1': first}) == [('2.1', 'A licence is granted.'), ('2.1', 'It is irrevocable.')]),
        ('時の指示語を拾う', [row[1] for row in pronoun_shift({'10.3': 'The time is fixed. A notice binds.'},
                                                          {'10.3': 'The time is fixed. A notice binds no later than that time.'})]
         == ['that time']),
    ]
    return len(cases), [name for name, ok in cases if not ok]


if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ['--self-test']:
        raise SystemExit('usage: _lib_sentence_occurrences.py --self-test')
    count, errors = selftest()
    print(f'self-test: {count - len(errors)} passed' + (f'; failed: {errors}' if errors else ''))
    raise SystemExit(1 if errors else 0)
