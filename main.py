import os

# One-shot TypeScript prompt formula for make.fun: a reusable, paste-ready
# prompt with placeholders that forces strict typing, explicit errors,
# tests-first, and a clean build+lint verification loop with proof
# of green checks required before anything counts as shipped.
ENTRY = """Build {{APP}} in {{STACK}} (TS strict). Spec: {{FEATURES}}; data: {{DATA}}; UI/API: {{INTERFACE}}.
Non-negotiable: strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes; ZERO any/as/@ts-ignore/!/eslint-disable. States=discriminated unions; parse ALL external input (env/API/storage/user) with zod at boundary, never cast. Async returns Result<T,E> or throws typed errors only; no empty catch/floating promises; handle loading/empty/error/offline. No TODO/stub/mock; no unjustified deps.
Process: 1) Restate spec+edge cases, list files. 2) Failing tests first: unit+integration—happy, invalid input, failure/retry, boundaries. 3) Smallest complete implementation. 4) Loop to green: tsc --noEmit, eslint --max-warnings=0, tests+coverage of changed code, prod build, run app, exercise {{SMOKE_FLOW}}.
Ship gate: paste real outputs (all exit 0), test count, files changed, assumptions. Any failure: fix root cause, rerun ALL—never weaken types/tests/lint. Done only with proof; else name blocker."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
