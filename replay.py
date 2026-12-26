#!/usr/bin/env python3
"""TB-N06 replay: an Ethereum-mainnet USDC arbiter-escrow agreement that
Timotheia cannot express today, plus the identical Base control.

No secret, no signature, no funds: both calls are dryRun plans.
Expected: ethereum -> HTTP 400 chain must be ...; base -> HTTP 200 valid.
"""
import json, urllib.request, urllib.error

PAYER = "0x7087C1a644cd78029721e808500Cf1A680f19ab9"   # claimant wallet (public)
PAYEE = "0x31980e39d8eb56f2c6407d926d320e221d431880"   # placeholder counterparty
ARBITER = "0xfc40fb4a69699aa72f44a6489a062bf523511c26" # placeholder third wallet

def call(chain):
    body = {"chain": chain, "payer": PAYER, "payee": PAYEE, "asset": "usdc",
            "amount": "20", "expiryHours": 72,
            "terms": "TB-N06 intent: 20 USDC arbiter escrow on Ethereum mainnet",
            "conditions": [{"type": "attest", "by": ARBITER}], "dryRun": True}
    req = urllib.request.Request(
        "https://api.timotheia.com/api/v1/agreements",
        data=json.dumps(body).encode(),
        headers={"content-type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return body, r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return body, e.code, json.loads(e.read())

for chain in ("ethereum", "base"):
    body, status, resp = call(chain)
    print(f"=== POST /api/v1/agreements chain={chain} dryRun -> HTTP {status}")
    print("request:", json.dumps(body))
    err = resp.get("error", {})
    print("valid:", resp.get("valid"), "| sideEffects:", resp.get("sideEffects"))
    if err:
        print("error.code:", err.get("code"))
        print("error.message:", err.get("message"))
    else:
        print("agreement plan returned; chain:", resp.get("chain"),
              "| fee:", resp.get("fee"))
    print()
