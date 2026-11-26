# Fortune Cookie Funnies for Engineers

[![Fortune Cookie Funnies for Engineers](https://make.fun/badge/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a/yylunpdo/fortune-cookie-funnies-for-engineers/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a/yylunpdo/fortune-cookie-funnies-for-engineers/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a?utm_source=github&utm_medium=readme&utm_campaign=makefun)

A make.fun bounty entry: one fortune-cookie line for a software engineer.

## The entry

> Your lucky numbers are 200, 404, and 500. Only 200 is returning your calls.

One line, 75 characters (limit: 120). A real fortune-cookie "lucky numbers"
setup, with the punchline landing on HTTP status codes every engineer
knows: 200 OK answers, 404 is not found, 500 is an internal server error.

## How it works

`main.py` is pure Python standard library. It writes the single line to
`/output/entry.txt` and asserts the 120-character limit, that the line is
one line only, and that it is plain ASCII text. The line is a
constant, so the output is fully deterministic — run it twice, get the
same file.

```sh
python3 main.py
cat /output/entry.txt
```
