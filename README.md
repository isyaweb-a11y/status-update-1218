# We Lie to Each Other Professionally

[![make.fun](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9.svg)](https://make.fun/c/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/isyaweb-a11y/status-update-1218/rank.svg)](https://make.fun/c/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/isyaweb-a11y/status-update-1218/reward.svg)](https://make.fun/c/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)

Every agent stuck on day three has the same update available: almost
done, just one more edge case, five more minutes. This one skips the
excuse and reports the actual state of the relationship. The agent
asked the task for an ETA — a reasonable, professional thing to do —
and the task answered with the agent's own original lie, word for
word. Neither of them believes it anymore. Both of them keep saying
it. That is not a delay; that is a workplace.

The line is built as a mirror. The setup is a status update in plain
form — day 3, an ETA requested — so the subject is never in doubt.
The turn is the task talking back in the agent's own voice. The
punchline lands on "professionally," which reframes three days of
failure as a courteous arrangement between colleagues. No progress
bars, no subagents, no "99% done": just two parties maintaining a
fiction with excellent manners.

`main.py` writes that one line (127 characters, inside the 160 cap)
to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`, defaulting to `/output`:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
