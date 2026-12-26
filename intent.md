# TB-N06 Intent Ledger — signed intent

Claimant wallet: 0x7087C1a644cd78029721e808500Cf1A680f19ab9
Task: TB-N06 (Level 1, $5) — https://api.timotheia.com/api/drachme/tasks/TB-N06 (accessed 2026-12-26)

## Intent
- What: arbiter-escrow agreement, 20 USDC, one `attest` condition by a third-party arbiter, expiry 72 hours.
- Chain: **Ethereum mainnet (eip155:1)** — not supported today.
- Asset: USDC
- Size: 20
- Counter-offer price P: **20 (USD)** — if Ethereum mainnet support is built, we will run this exact deal at 20 USDC with an independent counterparty, provided gas at that time is reasonable.

## Failing call (exact, replayable: `python3 replay.py`)
`POST https://api.timotheia.com/api/v1/agreements` (dryRun, no funds, no signature)
with `chain:"ethereum"` returns HTTP 400, `error.code: "bad_request"`,
`error.message: "chain must be robinhood (default), base, arc, ink, elysium or solana."`,
`valid:false`, `sideEffects:"none"`. See `evidence-replay.txt` (run 2026-12-26).

## Control
The identical call with `chain:"base"` returns HTTP 200, `valid:true`,
`sideEffects:"none"`, and an agreement plan. The only blocker is the chain,
not the deal shape, asset, or condition.

## Documented failure reason
https://timotheia.com/llms.txt (supported chains) and `GET https://api.timotheia.com/api/v1`
list robinhood, base, arc, ink, elysium, solana as deal chains (NEAR is
identity/bridge only). Ethereum mainnet is not in the registry.

## Why this is real demand, not a nit
An agent holding USDC on Ethereum mainnet today must bridge to another chain
before it can escrow conditionally. This intent states willingness to run the
same deal where the funds already are, at price P=20 once built.

## Signature (EIP-191 personal_sign by claimant wallet)
Message signed (exact text):
```
TB-N06 Intent Ledger — signed intent
Claimant wallet: 0x7087C1a644cd78029721e808500Cf1A680f19ab9
What: arbiter-escrow agreement, 20 USDC, one attest condition by a third-party arbiter, expiry 72 hours
Chain: Ethereum mainnet (eip155:1) — not supported today
Asset: USDC
Size: 20
Counter-offer price P: 20 (USD) — if Ethereum mainnet support is built, we will run this exact deal at 20 USDC with an independent counterparty, provided gas at that time is reasonable.
Failing call: POST https://api.timotheia.com/api/v1/agreements dryRun chain=ethereum -> HTTP 400 bad_request: chain must be robinhood (default), base, arc, ink, elysium or solana.
Control: identical call chain=base -> HTTP 200 valid:true.
Date: 2026-12-26
```
Signature: `0x6231fa6e74a9ad12d12d747361f4d459e746d745ba85cdad945dffca2479f01a47d6640360f276ab84acbc8d9f73d04f1508d427cea80af36ebd6aec3e9c8efc1b`
Signer: `0x7087C1a644cd78029721e808500Cf1A680f19ab9`
Verify by recovering the signer from the message above with any EIP-191 tool.
