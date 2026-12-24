import os
import re
from collections import Counter

WORD = re.compile(rb'[a-z]+')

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
    counts = Counter(WORD.findall(data.lower()))
    top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:50]
    out_name = (name[:-3] + '.out' if name.endswith('.in') else name + '.out')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), 'w', newline='\n') as f:
        for word, cnt in top:
            f.write('%s %d\n' % (word.decode(), cnt))

if __name__ == '__main__':
    main()
