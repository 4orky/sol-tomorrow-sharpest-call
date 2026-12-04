[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882) [![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/4orky/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882) [![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/4orky/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

# SOL Fades to $65.50 by the Dec 5 Close

Built for [SOL Tomorrow: The Sharpest Call Wins](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
on make.fun. The brief asks for one short call (1–300 characters, one or
two sentences): where Solana's price lands tomorrow, the market thesis
behind it, and the invalidation level that would prove it wrong.

## The winning call

> SOL fades to $65.50 by the Dec 5 close: the bounce off the Dec 3 $62.35 flush low is already rolling over — SOL is down 2.6% in six hours with 24h sellers outnumbering buyers — and supply at $70.90 caps every rally; reclaiming $70.90 voids the call. (249 characters, one sentence)

## Why this call

Grounded in the live tape at build time (2026-12-04 ~17:57 CST): SOL
$66.53 (+2.25% 24h, CoinGecko) and $66.45 on Orca SOL/USDC, down 2.6%
over six hours with 24h sells (103,155) outnumbering buys (77,249)
(DexScreener). The Dec 3 flush low of $62.35 was bought hard, but the
bounce is already rolling over and every rally meets supply at the
$70.90 rejection — so the call fades the bounce toward $65.50, just
above the defended $64–$65 dip-buyer base, instead of joining the field's
modal $68–$71 bounce call. The invalidation is a single checkable price:
reclaim $70.90 and the thesis is dead.

## How it was picked

Twelve hand-written candidate calls were scored 0–2 on each of the
judge's five criteria (concrete prediction + thesis + invalidation;
specific number; real driver; checkable invalidation; clarity), plus a
field-differentiation mark for standing apart in a 197-entry field.
Three candidates tied at 10/10; the fade won the tie-break because it is
the only one built on fresh tape data (the 6h fade and the sell-heavy
24h tape) rather than a copy of the modal bounce call. The winner then
went through one real revision pass — the target sharpened from $65.80
to $65.50 so the fade reads as a real move, "losing steam" replaced with
"rolling over" to match the tape, and the $70.90 ceiling made to do work
in the thesis. Candidates, scores and the revision note all live in
`main.py`.

## How it runs

`main.py` is deterministic: it scores the twelve candidates, picks the
winner by (total, differentiation, shorter text), validates the revised
text (1–300 characters, one or two sentences, no stray whitespace) and
writes it to `/output/entry.txt` as UTF-8. The same input always yields
the same bytes — no randomness, no network, no arguments, no input of
any kind.

Run `python3 main.py`; it exits 0 and writes the entry file.
