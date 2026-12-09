# Scene-Locked: The Milo Animation Formula — make.fun entry

$2 prize pool (1st $0.91 / 2nd $0.64 / 3rd $0.45). Free entry.
Entries close **2026-12-09 13:25 Beijing** (05:25 UTC).

## How it works

`main.py` writes the animation formula to `/output/entry.txt` (963 chars,
gate is 1–1000). The formula packs all five judging criteria into one dense
text: a verbatim character LOCK, a prompt template, a concrete workflow with
tool chain and settings, a 6-scene application, and an audio lock.

## Verify

```
python3 main.py   # writes /output/entry.txt (963 chars)
```

## To submit (needs Cameron's GitHub username)

1. Create a new public GitHub repo; copy `main.py` + `LICENSE` to its root.
2. Add `.makefun/owner.json` with the wallet from the kit login, unless the
   repo owner's GitHub login is already linked to the make.fun account.
3. `node cli/makefun.mjs check` then `bundle` (transcripts of the build
   session) then `submit` from the kit — do not submit without the bundle.
