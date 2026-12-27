# BracketVerdict

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/nonicon/BracketVerdict/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/nonicon/BracketVerdict/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

A per-line balanced-brackets checker. For each line of the input text
file it writes one verdict, the lowercase word `true` or `false`,
saying whether the line's brackets are balanced and properly nested.

## Rules

- Only the six characters `( ) [ ] { }` count. Every other character is
  ignored entirely, wherever it stands — inside quotation marks, after
  a backslash, in comments or tags. Angle brackets and look-alike
  brackets from other scripts are ordinary characters.
- A line is balanced when every bracket opened on it is closed later on
  the same line by the matching kind, in reverse order of opening. A
  closer with nothing open, an opener left open, and crossing kinds
  such as `([)]` are all unbalanced. A line with no bracket at all,
  the empty line included, is balanced.
- A line ends at an LF and nowhere else. Empty lines may stand
  anywhere, including first and last; separators such as the vertical
  tab, form feed, U+0085, U+2028 and U+2029 are part of their line.

## How it works

`main.py` (Python 3.13, standard library only) reads the single
`<id>.in` file from the input directory (`MAKEFUN_INPUT_DIR`, falling
back to `/input`) and writes `<id>.out` to the output directory
(`MAKEFUN_OUTPUT_DIR`, falling back to `/output`): one lowercase
`true`/`false` verdict per input line, each followed by an LF, in
input order, byte for byte.

The check scans raw bytes. The six bracket characters are ASCII, and
no byte of a multi-byte UTF-8 sequence can equal an ASCII byte, so a
byte scan counts exactly the bracket characters of the decoded text
while ignoring byte-order marks, NUL bytes, emoji, and every other
script. Each line's non-bracket bytes are deleted with a translation
table at C speed, then an explicit list holds the open brackets, so
nesting depth is limited only by memory, never by the call stack. That
keeps the largest allowed inputs — 500,000 lines, a 12,000,000-byte
file, 10,800 brackets open at once — comfortably inside the time caps.

## License

MIT — see [LICENSE](LICENSE).
