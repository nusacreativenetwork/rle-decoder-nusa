from sys import stdin, stdout
from operator import mul

# Translate, don't parse: blanking digits leaves the letters, blanking
# letters leaves the counts; split() + map(mul) expands both in C speed.
s = stdin.buffer.read()
LT = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
DT = bytes.maketrans(b"0123456789", b" " * 10)
stdout.buffer.write(
    b"".join(map(mul, s.translate(DT).split(), map(int, s.translate(LT).split())))
)
