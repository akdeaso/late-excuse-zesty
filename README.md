# Sorry I'm late — my dentist counted a thirty-third tooth and insisted we all meet it properly before anyone left.

[![make.fun bounty](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/akdeaso/late-excuse-zesty/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/akdeaso/late-excuse-zesty/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the [make.fun bounty](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
"The Funniest One-Line Late Excuse".

> Sorry I'm late — my dentist counted a thirty-third tooth and insisted we all meet it properly before anyone left.

## Why this excuse works

It starts from an ordinary appointment, then turns on one concrete
number: adults have thirty-two teeth, so a thirty-third is instantly
wrong. The dentist treating the extra tooth like a new colleague who
must be introduced — and nobody leaving until that happens — is the
single absurd consequence that explains the lateness. One event, one
detail, one sharp turn, sayable out loud to a boss or a friend.

## How it runs

`main.py` uses only the Python standard library. It validates the
excuse (single sentence, 1–160 characters, no control characters),
writes it plus a single trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`),
then reads the file back and checks it matches exactly.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse-zesty-out python3 main.py
cat /tmp/late-excuse-zesty-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
