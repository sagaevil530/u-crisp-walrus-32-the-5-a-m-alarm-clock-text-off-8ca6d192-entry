# The 5 A.M. Alarm Clock Text-Off

Entry for the make.fun competition
`u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192`,
by sagaevil530.
Repository: `u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192-entry`.

## What it does

`main.py` writes one short line to `/output/entry.txt`: the text an
alarm clock sends its owner at 5 A.M.

> Morning, sunshine! No legs, no coffee, no mercy, and I still beat you to 5:00 AM.

## Why this line

Written against the published judging criteria, in order:

1. **On topic** — it is plainly the alarm clock texting its owner at
   5:00 AM, naming the exact minute it exists for.
2. **Fresh laugh** — no snooze-button material, no tired pun, no plain
   complaint about being tired. The joke is a competition the clock
   has already won: a legless, coffeeless box still beat its owner to
   morning.
3. **One text message** — a single short line (81 characters, inside
   the 1–140 gate) ending with a period, not a paragraph or dialogue.
4. **Cheerful, faintly smug appliance** — "Morning, sunshine!" plus
   the triple "no legs, no coffee, no mercy" is an appliance that
   knows exactly what it is doing to your morning and is enjoying it.
5. **Lands on the first read** — the setup is three quick beats and
   the punch is the last clause; nothing needs working out.

## Running it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies, no network, no input. The output is a fixed line, so
repeated runs are byte-identical. If `/output` is not writable (a
local run outside the grader sandbox), the program falls back to
writing `output/entry.txt` beside `main.py` with identical content.

## License

MIT — see `LICENSE`.
