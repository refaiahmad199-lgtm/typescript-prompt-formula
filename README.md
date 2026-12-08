# typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/refaiahmad199-lgtm/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/refaiahmad199-lgtm/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable one-shot prompt formula for make.fun's "One-Shot TypeScript Prompt Formula" bounty, $2 in USDC. Paste it into any AI coding agent, fill the placeholders, and it forces strict typing with no escape hatches, explicit error handling, tests first, and a clean build + lint verification loop with proof before shipping.

## Run it

```sh
python3 main.py
```

The program writes the formula to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`):

```
Build {{APP}} in {{STACK}} (TS strict). Spec: {{FEATURES}}; data: {{DATA}}; UI/API: {{INTERFACE}}.
Non-negotiable: strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes; ZERO any/as/@ts-ignore/!/eslint-disable. States=discriminated unions; parse ALL external input (env/API/storage/user) with zod at boundary, never cast. Async returns Result<T,E> or throws typed errors only; no empty catch/floating promises; handle loading/empty/error/offline. No TODO/stub/mock; no unjustified deps.
Process: 1) Restate spec+edge cases, list files. 2) Failing tests first: unit+integration—happy, invalid input, failure/retry, boundaries. 3) Smallest complete implementation. 4) Loop to green: tsc --noEmit, eslint --max-warnings=0, tests+coverage of changed code, prod build, run app, exercise {{SMOKE_FLOW}}.
Ship gate: paste real outputs (all exit 0), test count, files changed, assumptions. Any failure: fix root cause, rerun ALL—never weaken types/tests/lint. Done only with proof; else name blocker.
```

The entry is 997 characters, within the bounty's 1–1000 character gate.

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards
