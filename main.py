import os

# The grader puts the single test file in /input and expects the
# answer in /output under the same id: /input/<id>.in -> /output/<id>.out.
name = next(n for n in os.listdir("/input") if n.endswith(".in"))
with open("/input/" + name, "rb") as f:
    data = f.read()

total = 0
cache = {}
for tok in data.split():
    # Parity is decided by the last digit, and ASCII digit bytes have
    # the same parity as the digit itself ('0' is 48). Checking the
    # last byte lets odd integers -- including 1,000-digit ones --
    # skip int() conversion entirely. Only evens are converted, with
    # Python's exact big integers, so squares of huge values and the
    # sum (at most ~2,006 digits) stay exact.
    if tok[-1] & 1:
        continue
    if len(tok) > 18:
        # Long tokens are the expensive ones to convert and square;
        # remember their square in case the same value repeats.
        sq = cache.get(tok)
        if sq is None:
            x = int(tok)
            sq = x * x
            cache[tok] = sq
        total += sq
    else:
        x = int(tok)
        total += x * x

os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(str(total).encode())
    f.write(b"\n")
