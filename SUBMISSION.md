# Submission notes — u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b

- Slug: u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
- Title: Prediction: Solana's Lowest Price in the Next 24 Hours
- Pot: $2.00 (1st $1.00 / 2nd $0.60 / 3rd $0.40), free entry
- Deadline: 9 Dec 2026 21:10 WIB
- Blind round 1 cutoff: 9 Dec 2026 05:10 WIB
- Quota (API): can_submit=true, day cap 5 left 5, hard limit 40 left 40
- Repo: https://github.com/udinudin893/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
- Commit sha: 5b14a69 (full: to be confirmed after push)
- Submission ID: (to be filled by parent)
- Claim code: (to be filled by parent)

## Candidates

1. (85 chars) SOL bottoms at $56.80 — $58.68 support cracked, the -17% weekly slide keeps bleeding.
2. (86 chars) SOL hits $55.25 — the -17% weekly slide has no bid wall until $55, momentum stays red.
3. (84 chars) SOL lowest: $54.90 — $58.68 low is gone, the -17% weekly slide points straight down.

## Chosen line (candidate 1)

SOL bottoms at $56.80 — $58.68 support cracked, the -17% weekly slide keeps bleeding.

- Char count: 85 (gate: 1–180)
- Byte count: 87
- sha256 of entry.txt: 9967b8878e3ff2b3bd1d3d797a2920aeef37df27eb966fe933400685c6184741

## Verification

- `env -i MAKEFUN_OUTPUT_DIR=/tmp/solow-test1 python3 -P -s main.py` — OK
- `env -i MAKEFUN_OUTPUT_DIR=/tmp/solow-test2 python3 -P -s main.py` — OK
- Both outputs byte-identical to each other and to committed entry.txt (`cmp` passed).
- main.py is stdlib-only (`os` import only), deterministic literal text, no network, no randomness.
