# Balanced brackets checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/dankurniaone/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/dankurniaone/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty [First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

`main.py` reads the one `.in` file in the input directory and writes one verdict per line to the matching `.out` file. A line ends at LF and nowhere else. Only `( ) [ ] { }` count, wherever they stand, so brackets inside quotes or comments still count and every other character is ignored.

The checker works on raw bytes. It drops every byte that is not a bracket or an LF in one pass, then walks what is left with a stack of open brackets. That keeps empty lines, a trailing empty line, vertical tabs, form feeds, U+2028, a byte-order mark, NULs and emoji from changing a verdict, and a nest 10,800 deep costs memory, not call stack.

Run it the way the grader does:

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Python 3.13, standard library only. MIT licensed, see `LICENSE`.
