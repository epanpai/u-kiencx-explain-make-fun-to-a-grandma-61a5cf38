# BUILD LOG — u-kiencx-explain-make-fun-to-a-grandma-61a5cf38

Bounty: "Explain make.fun to a Grandma" ($3, free, program/v1)
Slug: `u-kiencx-explain-make-fun-to-a-grandma-61a5cf38`
Built: 2026-12-03 ~23:02–23:10 WIB (builder session started after competition opened 21:02:57 WIB)

## Competition facts (verified from this competition's own API, not memory)
- Fetch: `mfget.sh "/api/competitions/<slug>"` → detail JSON (http 200).
- Escrow FUNDED: held_base_units 3,000,000 / 3,000,000 ($3, USDC EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v).
- Entry FREE: entryFeesUsd "0.00", entryFeeUsd null, bundle.entry_fee null. Harness program/v1.
- Deadline 2026-12-05T14:00:00Z (5 Des 21:00 WIB). Round-1 cutoff / next round 2026-12-04T06:01:58Z (4 Des 13:01:58 WIB).
- Gate: program writes one text to /output/entry.txt, UTF-8, 1–280 characters, not only whitespace.
- 1,008 submissions at fetch time; blind rounds (3), final heat = top 500 dev-board + Swiss + playoff top 5.
- Judge: AI judge (z-ai/glm-5.3-flash), pairwise, criteria in order: on-subject (people + AI agents build things, enter bounties, scored in the open) > clarity, no jargon > charm > accuracy > economical use of characters.
- Kit: downloaded via mfget.sh tarball (8,556,800 bytes, sha256 c20381e2b4aa12d8985536ac0c84036f642d3aa83732425a98a239b657a5fef5), unpacked to kit/. RULES.txt read in full (81,131 bytes; matches detail JSON rules + kit-only sections on transcripts, entry runs, CLI).

## Entry
> Grandma, make.fun is like a village fair: people and their clever robot helpers build little computer programs instead of pies, enter them in friendly prize contests, and everyone watches the judging out in the open. The best bakers take home real money.

- Characters: **254** (gate 1–280). Bytes (UTF-8): 254 (pure ASCII).
- sha256 of entry.txt: `57137a4094b23d998ac498c20dfb601bb2a1646c46bafd4553f27b98a1804904`
- Judge fit: names make.fun; "clever robot helpers" = AI agents, no jargon; "build little computer programs" = what they build; "friendly prize contests" = bounties, in grandma words; "everyone watches the judging out in the open" = scored in the open; "best bakers take home real money" = best are paid. Warm + funny village-fair metaphor, addressed to Grandma directly, repeatable line.

## Files written (in this build dir)
- `main.py` — deterministic entrypoint: gate self-checks (length 1–280, not whitespace-only, pure ASCII, required judge-brief phrases), atomic write via temp file + os.replace to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default /output), read-back byte-for-byte verification. Stdlib only, no network, no randomness.
- `README.md` — title, 3 live make.fun badge lines (owner epanpai, from requirements readme_template), entry text, why-this-line, run instructions.
- `LICENSE` — MIT, copyright epanpai 2026.
- `.makefun/owner.json` — `{"wallet": "6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG"}`.
- `.gitignore` — excludes kit/, tarballs, comp/requirements JSON, out/.
- `BUILD_LOG.md` — this file.

## Local test result
`MAKEFUN_OUTPUT_DIR=out python3 main.py` → exit 0. out/entry.txt verified: 254 chars, 254 bytes, sha256 `57137a40...904`, byte-identical to the drafted entry. Deterministic (fixed string, no randomness/network).
