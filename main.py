import heapq
import os
from collections import Counter

# One C-level pass: A-Z -> a-z, a-z kept, every other byte -> space.
# Then split() yields exactly the maximal [a-z]+ runs, lowercased.
_TABLE = bytes.maketrans(
    bytes(range(256)),
    bytes((c + 32 if 65 <= c <= 90 else c if 97 <= c <= 122 else 32)
          for c in range(256)))

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = sorted(
        n for n in os.listdir(in_dir) if os.path.isfile(os.path.join(in_dir, n)))
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    counts = Counter(data.translate(_TABLE).split())
    top = heapq.nsmallest(50, counts.items(), key=lambda kv: (-kv[1], kv[0]))
    out_name = (name[:-3] + '.out' if name.endswith('.in') else name + '.out')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), 'w', newline='\n') as f:
        for word, cnt in top:
            f.write('%s %d\n' % (word.decode(), cnt))

if __name__ == '__main__':
    main()
