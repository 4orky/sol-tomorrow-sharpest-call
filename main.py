"""SOL Tomorrow: The Sharpest Call Wins — deterministic entry publisher.

Brief: one short call (1-300 chars, one or two sentences) predicting where
Solana's price lands tomorrow (2026-12-05), with a market thesis and a
named invalidation level. The judge weighs, most important first:
  1. concrete price prediction + stated thesis + named invalidation
  2. specific forecast (a number or tight range, not vague direction)
  3. market thesis with a real driver (flows, positioning, catalysts,
     liquidity, key level)
  4. invalidation level at a price a reader could actually check
  5. clear, within one or two sentences

Grounding (fetched 2026-12-04 ~17:57 CST, before writing):
  - SOL $66.53, +2.25% 24h (CoinGecko public API)
  - SOL $66.45 on Orca SOL/USDC, -2.6% over 6h, 24h sells 103,155 vs
    buys 77,249 (DexScreener public API)
  - Dec 3 flush low $62.35 was bought hard; rejection near $70.90;
    overhead supply $70-$71.50 (bounty submissions record, corroborated
    across many entries)
  - BTC bounced $51,289 -> $52,467 the same session

Method: twelve hand-written candidate calls were scored 0-2 on each of
the five judge criteria (max 10), plus a 0-2 field-differentiation mark
for standing apart from the modal entry in a 197-entry field that is
overwhelmingly long-biased $68-$71 bounce calls. The winner is picked by
(total, differentiation, shorter text) — deterministic, no randomness,
no network, no input. The winner then went through one real revision
pass (see REVISION note below); the revised text is what ships.
"""

import pathlib

# Each candidate: id, v1 text, per-criterion scores (c1..c5), differentiation.
# Scores were assigned by hand against the brief before the winner was picked.
CANDIDATES = [
    {
        "id": "c01-bounce-6850",
        "text": (
            "SOL closes Dec 5 at $68.50: dip buyers defended the Dec 3 "
            "$62.35 flush low and BTC's bounce off $51,289 lifts beta, "
            "but the $70.90 rejection caps the move; a daily close below "
            "$64.45 voids the call."
        ),
        "scores": (2, 2, 2, 2, 2),
        "differentiation": 0,  # the modal call; dozens of entries say this
    },
    {
        "id": "c02-fade-6550",
        "text": (
            "SOL fades to $65.80 by the Dec 5 close: the bounce off the "
            "Dec 3 $62.35 flush low is already losing steam — SOL is down "
            "2.6% in six hours with 24h sellers outnumbering buyers — and "
            "supply at $70.90 caps rallies; reclaiming $70.90 voids the call."
        ),
        "scores": (2, 2, 2, 2, 2),
        "differentiation": 2,  # contrarian fade; cites fresh tape data no
        # other entry uses (DexScreener 6h fade, sell-heavy 24h tape)
    },
    {
        "id": "c03-squeeze-6920",
        "text": (
            "SOL lands at $69.20 tomorrow: the $62.35 flush cleared "
            "leveraged longs, fresh shorts are piling in, and a short "
            "squeeze into the $70.90 shelf is the path of least "
            "resistance; losing $64.45 invalidates it."
        ),
        "scores": (2, 2, 1, 2, 2),  # short-positioning claim not verified
        "differentiation": 1,
    },
    {
        "id": "c04-range-chop",
        "text": (
            "SOL closes tomorrow at $67.00, grinding sideways: buyers hold "
            "$64-$65 after the $62.35 flush, sellers cap $70-$71.50, and "
            "with no fresh catalyst the range holds; a close outside "
            "$64-$71 breaks the call."
        ),
        "scores": (2, 1, 1, 1, 2),  # wide range, invalidation is a barn door
        "differentiation": 0,
    },
    {
        "id": "c05-breakout-7040",
        "text": (
            "SOL prints $70.40 on Dec 5: the Dec 3 flush to $62.35 was "
            "bought hard, BTC reclaimed $52,467, and momentum carries SOL "
            "through the $69 shelf to the $70.90 rejection zone; a close "
            "below $66.00 kills it."
        ),
        "scores": (2, 2, 2, 2, 1),  # "momentum carries" is hand-waving
        "differentiation": 1,
    },
    {
        "id": "c06-stall-6620",
        "text": (
            "SOL closes Dec 5 at $66.20 — the relief bounce off the "
            "$62.35 low stalls under $70.90 supply while 24h sell volume "
            "(103k sells vs 77k buys) keeps pressure on; a daily close "
            "above $70.90 or below $62.35 voids the call."
        ),
        "scores": (2, 2, 2, 2, 1),  # two-sided invalidation muddies the call
        "differentiation": 1,
    },
    {
        "id": "c07-mid-6800",
        "text": (
            "SOL ends Dec 5 at $68.00: the $62.35 low held twice, dip "
            "buyers are defending $64-$65, and BTC's $51,289 to $52,467 "
            "bounce drags SOL halfway back toward the $70.90 rejection; "
            "below $63.20 the thesis is dead."
        ),
        "scores": (2, 2, 2, 2, 2),
        "differentiation": 0,  # clean, but another copy of the modal call
    },
    {
        "id": "c08-retest-6480",
        "text": (
            "SOL slips to $64.80 tomorrow: the bounce is fading (down 2.6% "
            "in 6h), sellers dominate the tape, and without a BTC push "
            "past $53,000 SOL retests the $64-$65 base; a close above "
            "$69.10 invalidates it."
        ),
        "scores": (2, 2, 1, 2, 2),  # leans on an unverified BTC $53k trigger
        "differentiation": 1,
    },
    {
        "id": "c09-squeeze-6950",
        "text": (
            "SOL closes Dec 5 at $69.50, squeezing shorts into the $70.90 "
            "shelf: the $49.5M long flush reset positioning, OI is "
            "rebuilding on fresh shorts, and the $62.35 low is now "
            "defended support; a daily close under $64.45 proves it wrong."
        ),
        "scores": (2, 2, 1, 2, 2),  # flush/OI figures not verified first-hand
        "differentiation": 1,
    },
    {
        "id": "c10-chop-6750",
        "text": (
            "SOL lands $67.50 on Dec 5: neither bulls nor bears win — the "
            "$62.35 flush low holds, the $70.90 ceiling holds, and SOL "
            "chops the middle of the $64-$71 range on thinning weekend "
            "flows; a close outside that range voids it."
        ),
        "scores": (2, 1, 1, 1, 2),  # range call, invalidation too wide
        "differentiation": 0,
    },
    {
        "id": "c11-stuck-6650",
        "text": (
            "SOL closes tomorrow at $66.50, stuck between the defended "
            "$62.35 flush low and $70.90 supply: the 6h fade (-2.6%) and "
            "sell-heavy tape say the bounce is spent, but dip buyers at "
            "$64-$65 stop a retest; above $70.90 or below $62.35 kills "
            "the call."
        ),
        "scores": (2, 2, 2, 1, 1),  # two-sided invalidation, indecisive
        "differentiation": 1,
    },
    {
        "id": "c12-breakout-7120",
        "text": (
            "SOL hits $71.20 on Dec 5: the flush to $62.35 flushed weak "
            "hands, BTC's bounce is gaining steam, and a break of the "
            "$70.90 shelf triggers stops and momentum chasers; a daily "
            "close below $66.00 invalidates the breakout."
        ),
        "scores": (2, 2, 1, 2, 1),  # "gaining steam" is generic, not a driver
        "differentiation": 1,
    },
]

# REVISION (second pass on the winner, c02):
# Weaknesses found in v1: (a) $65.80 sits only 0.7% under spot $66.53,
# which reads as a non-call — sharpened to $65.50, a real fade that still
# respects the defended $64-$65 dip-buyer base; (b) "losing steam" is
# vague — replaced with "rolling over", which matches the -2.6% 6h tape;
# (c) "caps rallies" softened the level — tightened to "caps every rally"
# to make the $70.90 ceiling do work in the thesis, not just sit in the
# invalidation clause. Nothing else changed; driver, invalidation and
# structure are untouched. Revised text (249 chars, one sentence):
REVISED_WINNER = (
    "SOL fades to $65.50 by the Dec 5 close: the bounce off the Dec 3 "
    "$62.35 flush low is already rolling over — SOL is down 2.6% in six "
    "hours with 24h sellers outnumbering buyers — and supply at $70.90 "
    "caps every rally; reclaiming $70.90 voids the call."
)

# RE-SCORE (second pass, finisher round): the scores above attach to the
# v1 text, but the shipped text is the revised one, so the revised text
# is re-scored on its own against the same five judge criteria before
# it ships — a revision that quietly changed the price, the driver or
# the invalidation would otherwise sail through unchecked:
#   c1 concrete prediction + thesis + invalidation: 2 ($65.50 target,
#      6h fade + sell-heavy tape + $70.90 supply, reclaim-$70.90 void)
#   c2 specific forecast, a number not a mood: 2 ($65.50, not a range)
#   c3 real driver (flows/levels, not generic fear): 2 (-2.6% 6h,
#      103k sells vs 77k buys, $70.90 supply cap)
#   c4 checkable invalidation at a real price: 2 ($70.90 reclaim)
#   c5 clear, one sentence: 2 (249 chars, one sentence)
# Still 10/10, differentiation still 2 (the contrarian fade in a field
# of modal $68-$71 bounce calls). publish_entry asserts both, plus that
# the shipped text still carries the target and invalidation prices the
# revision note promises — if either ever drifts, the run fails loudly
# instead of shipping a call nobody scored.
REVISED_SCORES = (2, 2, 2, 2, 2)
REVISED_DIFFERENTIATION = 2
REVISED_TARGET = "$65.50"
REVISED_INVALIDATION = "$70.90"

ENTRY_PATH = pathlib.Path("/output/entry.txt")
LIMIT = 300


def total(candidate):
    return sum(candidate["scores"])


def pick_winner(candidates):
    # Deterministic: highest total, then highest differentiation (stands
    # apart in a 197-entry field), then shortest text. c01 and c07 also
    # total 10, but both score 0 on differentiation — they are copies of
    # the modal bounce call. c02 wins on the tie-break.
    return max(
        candidates,
        key=lambda c: (total(c), c["differentiation"], -len(c["text"])),
    )


def validate_entry(text):
    if not (1 <= len(text) <= LIMIT):
        raise SystemExit(
            f"entry runs {len(text)} characters; the brief allows 1-{LIMIT}"
        )
    if text != text.strip():
        raise SystemExit("entry carries stray space at an end")
    if not text.strip():
        raise SystemExit("entry is only white space")
    # One or two sentences: at most two sentence-terminating periods
    # that are not part of a decimal price (a period followed by a space
    # and a capital letter, or the final character).
    import re

    terminators = re.findall(r"\.(?=\s+[A-Z]|\s*$)", text)
    if not (1 <= len(terminators) <= 2):
        raise SystemExit(
            f"entry has {len(terminators)} sentences; the brief allows 1-2"
        )
    return text


def publish_entry():
    winner = pick_winner(CANDIDATES)
    assert winner["id"] == "c02-fade-6550", "winner changed; re-check scores"
    final = validate_entry(REVISED_WINNER)
    # Second-pass guard: the shipped text is the revised text, so it must
    # still earn the re-score above and still carry the target and
    # invalidation prices the revision note promises.
    assert sum(REVISED_SCORES) == 10, "revised text lost points; re-score it"
    assert REVISED_DIFFERENTIATION == 2, "revised text lost its edge"
    assert REVISED_TARGET in final, "shipped text lost its target price"
    assert REVISED_INVALIDATION in final, "shipped text lost its invalidation"
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(final, encoding="utf-8")
    print(f"winner: {winner['id']} (score {total(winner)}/10)")
    print(f"entry ready: {len(final)} characters in {ENTRY_PATH}")


if __name__ == "__main__":
    publish_entry()
