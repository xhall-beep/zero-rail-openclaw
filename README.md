# The $0 Rail — an OpenClaw operator that proves before it claims

OpenClaw Challenge: Round 2 entry. Track: **Workshop Wonders**.
North Pole Security (NVIDIA OpenShell) is **not claimed** until OpenShell
actually runs and a video shows it — see Honest state below.

An agent with real tools needs rails that are enforced, not promised.
The $0 Rail is a policy-gated operator skill for OpenClaw, designed to run
inside NVIDIA OpenShell: allowed work (read status, health checks, write
reports in its workspace) completes and closes **DONE-verified with numbers**;
spend, delete, publish, send, network egress, path escapes, and anything not
on the allowlist are **HELD with the exact reason**. ACKED != DONE.
Unverified is labelled UNPROVEN. Nothing is invented.

## Run it ($0, no keys)
```sh
sh demo/demo.sh
python3 -m unittest discover -s tests -v   # 10 tests
```
Demo result on the build host: DONE 3/8 + HELD 5, spent 0.

## Layout
- `src/zero_rail.py` — policy engine + operator + close-out (stdlib only)
- `skills/zero-rail/SKILL.md` — OpenClaw skill
- `policy/openshell-policy.yaml` — OpenShell policy, default-deny, no egress
- `tests/test_zero_rail.py` — 10 tests
- `demo/demo.sh` — public-safe demo, mock data only

## Honest state (re-verified 2026-12-17)
Node v24.23.0 and Docker 27.5.1 ARE present on the build VM (checked
2026-12-16). OpenClaw 2026.12.13 (f3484c0) IS installed via Bun and the
binary runs (`--version` verified 2026-12-17); it is not on PATH, so a
bare `openclaw` lookup misses it — that is a PATH fact, not an install
failure. (An earlier npm route hit a 403 policy_denied on a dependency;
the Bun route landed.) OpenShell is NOT installed and its run remains
UNPROVEN: this host has Docker 27.5.1 (below OpenShell's 28+ floor), no
systemd user bus, and no KVM. Until OpenShell actually runs, this entry
is Workshop-ready and North-Pole-UNPROVEN — the demo video says so on
camera. The policy engine, tests (10/10), and demo numbers above are
measured, not claimed.
