# Fastest Run-Length Decoder in Python 3.13

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/hioraeriska/rledec3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/hioraeriska/rledec3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13".
`main.py` separates letters from count tokens with `bytes.translate`,
resolves the common one- and two-digit counts through a small lookup
table (longer counts fall back to `int()`), and accumulates each decoded
run into a `bytearray`. Python 3.13, standard library only.
