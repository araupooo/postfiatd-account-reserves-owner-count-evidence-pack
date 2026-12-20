# Postfiatd account reserves and owner-count evidence pack

Date: 2026-12-20. Pinned postfiatd `0085a1ff885d6a446369cf73a4430f75af22be55`.
Labels: verified (local model/pinned text), documented-only, unproven.

## Protocol map
| Area | Source | Rule | Label |
|---|---|---|---|
| reserve formula | `include/xrpl/protocol/Fees.h:49-52` accountReserve | reserve + ownerCount * increment (drops) | verified formula/model |
| fee fields | Fees.h Fees struct | base / reserve / increment per ledger | verified pinned text |
| owner count | `include/xrpl/ledger/View.h:400-405`, PaymentSandbox.h:66-93 | ownerCountAdj; sandbox tracks max owner count | documented-only |
| reserve voting | FeeVote (src/xrpld/app/misc/FeeVote.h) | validators vote fee/reserve settings | documented-only |
| amendment gating | `src/xrpld/rpc/detail/Handler.h:82` | rpcAMENDMENT_BLOCKED | verified model |

Example base 10 XRP / increment 2 XRP in harness are model inputs, documented-only as live network values (not verified on PostFiat network).

## Negative cases
insufficient reserve, owner-count inflation (10 owners = 30 XRP reserve, +20 locked), reserve spike locking (base 10->50, spendable 0 at 25), duplicate object creation, expired last-ledger-sequence, amendment-blocked — verified local model logs/harness.json.

## What this does not prove
Live PostFiat reserve values, voting outcomes, deletion/refund behavior in production unproven; no live account touched.
