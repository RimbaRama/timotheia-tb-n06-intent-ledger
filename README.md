# Timotheia Drachme TB-N06 — Intent Ledger

Signed intent for a deal Timotheia cannot express today: a 20 USDC
arbiter-escrow agreement on **Ethereum mainnet**, with a counter-offer to run
it at price P=20 once built.

- `intent.md` — the signed intent (what, chain, asset, size, counter-offer)
- `replay.py` — replay script, no secret/signature/funds (dryRun only).
  Run: `python3 replay.py`
  Expected: ethereum -> HTTP 400 chain error; base control -> HTTP 200 valid.
- `evidence-replay.txt` — captured replay output, 2026-12-26.

Task: TB-N06, https://api.timotheia.com/api/drachme/tasks/TB-N06
Claimant wallet: 0x7087C1a644cd78029721e808500Cf1A680f19ab9
