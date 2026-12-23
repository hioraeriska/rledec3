import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    # Split the line into its two interleaved streams with C-speed
    # translation: letters become separators so split() yields the count
    # tokens, and deleting digits leaves the letters in pair order.
    counts = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
    ).split()
    letters = data.translate(None, b"0123456789\n")

    # Most counts in a long line are one or two digits, so a small table
    # for 1..99 resolves nearly every token with one dict lookup; the
    # rare longer count falls back to int(). Building only 99 entries
    # keeps the setup cost far below a table covering every count.
    # Index directly by letter byte, but only build the 26 real entries.
    single = [b""] * 97 + [bytes([c]) for c in range(97, 123)]
    out = bytearray()
    extend = out.extend
    if len(data) < 2000:
        for letter, token in zip(letters, counts):
            extend(single[letter] * int(token))
    else:
        table = {str(n).encode(): n for n in range(1, 100)}
        lookup = table.get
        for letter, token in zip(letters, counts):
            n = lookup(token)
            extend(single[letter] * (n if n is not None else int(token)))
    extend(b"\n")

    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(out)


main()
