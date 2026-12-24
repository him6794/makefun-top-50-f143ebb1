import heapq
import os
from collections import Counter

# One C-level pass over the raw bytes: A-Z folds to a-z, a-z is kept,
# and every other byte becomes a space. Splitting the result then yields
# exactly the maximal runs of ASCII letters, already lowercased -- the
# same tokenisation as a case-insensitive [A-Za-z]+ scan, without
# materialising a lowered copy of the whole input first.
_TABLE = bytes.maketrans(
    bytes(range(256)),
    bytes((c + 32 if 65 <= c <= 90 else c if 97 <= c <= 122 else 32)
          for c in range(256)))


def count_words(data):
    """Count maximal ASCII-letter runs in *data*, case-insensitively."""
    return Counter(data.translate(_TABLE).split())


# Bytewise inversion (b -> 255-b) turns "word asc" into a descending key,
# so one nlargest pass orders by count desc, then word asc. A trailing
# 0xff sentinel keeps prefix words first ('z' before 'zz') under
# descending comparison.
_INV = bytes.maketrans(bytes(range(256)), bytes(255 - b for b in range(256)))


def top_words(counts, limit=50):
    """The *limit* most frequent words: count desc, then word asc."""
    return heapq.nlargest(
        limit, counts.items(),
        key=lambda kv: (kv[1], kv[0].translate(_INV) + b'\xff'))


def output_name(name):
    """The output file for an input named *name* (``x.in`` -> ``x.out``)."""
    return name[:-3] + '.out' if name.endswith('.in') else name + '.out'


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = sorted(
        n for n in os.listdir(in_dir)
        if os.path.isfile(os.path.join(in_dir, n)))
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    top = top_words(count_words(data))
    os.makedirs(out_dir, exist_ok=True)
    payload = b''.join(word + b' ' + str(cnt).encode() + b'\n'
                       for word, cnt in top)
    with open(os.path.join(out_dir, output_name(name)), 'wb') as f:
        f.write(payload)


if __name__ == '__main__':
    main()
