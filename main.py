import os

# Only these bytes can change an answer: the six brackets and LF.
# Every other byte is dropped in one C-level pass, so UTF-8 text, a BOM,
# NULs, emoji and look-alike brackets never reach the checker, and no
# separator other than LF can end a line.
KEEP = b"()[]{}\n"
DELETE = bytes(c for c in range(256) if c not in KEEP)
MATCH = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {
LF = 10
TRUE = b"true\n"
FALSE = b"false\n"


def verdicts(data):
    out = []
    append = out.append
    stack = bytearray()
    push = stack.append
    pop = stack.pop
    match = MATCH
    bad = False
    for c in data.translate(None, DELETE):
        if c == LF:
            append(FALSE if bad or stack else TRUE)
            del stack[:]
            bad = False
        elif bad:
            continue
        elif c == 40 or c == 91 or c == 123:  # ( [ {
            push(c)
        elif stack and stack[-1] == match[c]:
            pop()
        else:
            # A closer with nothing matching open: crossing kinds and a
            # closer on an empty stack both land here. The line is lost,
            # but scanning still has to reach its LF.
            bad = True
            stack.clear()
    if data and not data.endswith(b"\n"):
        out.append(b"false\n" if bad or stack else b"true\n")
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(verdicts(data))


if __name__ == "__main__":
    main()
