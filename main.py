"""BracketVerdict: per-line balanced-bracket checker.

Reads the one ``<id>.in`` file from the input directory and writes
``<id>.out`` to the output directory, one verdict per input line.

Rules implemented exactly as specified:
- A line ends at an LF (``\\n``) and nowhere else. Every line ends with
  an LF, the last one too, and no further line follows it. Empty lines
  may stand anywhere, including first and last, so the text is never
  stripped or split with ``splitlines`` (which would also break lines at
  vertical tabs, form feeds, U+0085, U+2028, U+2029, and friends).
- Only the six characters ``( ) [ ] { }`` count. Every other character
  is ignored entirely, wherever it stands: inside quotation marks,
  after a backslash, in comments or tags, and beside any other
  character. Angle brackets and look-alike brackets from other scripts
  are ordinary characters.
- A line is balanced when every bracket opened on it is closed later on
  the same line by the matching kind, in reverse order of opening. A
  closer with nothing open, an opener left open, and crossing kinds such
  as ``([)]`` are all unbalanced. A line with no bracket at all (the
  empty line included) is balanced.
- The answer is byte for byte: the lowercase word ``true`` or ``false``
  followed by an LF, once per input line, in input order.

The check works on raw bytes. The six bracket characters are ASCII, and
no byte of a multi-byte UTF-8 sequence can equal an ASCII byte, so
scanning bytes counts exactly the bracket characters of the decoded
text while ignoring byte-order marks, NUL bytes, emoji, and every other
script for free. An explicit list holds the open brackets, so nesting
depth is limited only by memory, never by the call stack.
"""

import os

# Every byte value except the six bracket bytes; deleting these from a
# line leaves exactly its bracket characters, in order, at C speed.
_NON_BRACKETS = bytes(b for b in range(256) if b not in b"()[]{}")

# Matching opener for each closer byte.
_OPENER_FOR = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {


def is_balanced(line):
    """Return True when the brackets on one line (bytes) are balanced."""
    stack = []
    push = stack.append
    pop = stack.pop
    opener_for = _OPENER_FOR
    for byte in line.translate(None, _NON_BRACKETS):
        if byte in opener_for:
            # A closer must match the most recently opened bracket.
            if not stack or pop() != opener_for[byte]:
                return False
        else:
            push(byte)
    return not stack


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(name for name in os.listdir(input_dir)
                   if name.endswith(".in"))
    if not names:
        return
    in_name = names[0]
    out_name = in_name[:-3] + ".out"

    with open(os.path.join(input_dir, in_name), "rb") as handle:
        data = handle.read()

    # Split at LF only. A trailing LF ends the last line and starts no
    # further line, so drop the single empty piece it leaves behind;
    # an empty last line (two trailing LFs) survives as an empty piece.
    lines = data.split(b"\n")
    if lines and lines[-1] == b"" and data.endswith(b"\n"):
        lines.pop()
    elif not data:
        lines = []

    verdicts = [b"true" if is_balanced(line) else b"false"
                for line in lines]

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        if verdicts:
            handle.write(b"\n".join(verdicts) + b"\n")


if __name__ == "__main__":
    main()
