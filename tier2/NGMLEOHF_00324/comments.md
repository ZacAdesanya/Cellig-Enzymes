# NGMLEOHF_00324 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 333 aa | Atlas hash: 1d40526803d2c33cb6bdec60e7077d44

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.139 |
| Mean pLDDT | 0.444 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This sequence was predicted using ESMFold2 but is not currently in the Atlas (no cluster membership data available). Structural confidence is very low — pTM 0.14, mean pLDDT 0.44 — suggesting the model sees most of this as intrinsically disordered rather than a well-folded domain, which is consistent with what the [ESMC](https://biohub.ai/models/esmc) SAE features show.

The dominant signal across nearly the entire sequence (residues 2–333) is low-complexity, disordered character — the top feature flags repetitive, Arg/Ser/Pro-enriched flexible segments, and a secondary feature picks up multiple stretches consistent with simple helical or low-complexity tracts. Looking at the sequence itself, this makes sense: it is heavily loaded with Arg clusters (e.g., RRRRR near position 60, RRRR near position 150), Ala repeats, and scattered Ser/Thr residues. Features for cysteine-centered motifs fire at several individual Cys positions (23, 32, 122, 156, 190, 247, 257, 300, 320), and a Ser/Thr/Arg-rich targeting leader signal activates at the N-terminus and in multiple internal stretches. All top feature values fall in the 0.45–0.68 range (moderate reliability), so treat these as hypotheses rather than firm annotations.

Would you like to run a similarity search to find Atlas clusters with similar [ESMC](https://biohub.ai/models/esmc) SAE feature profiles? That could reveal whether related sequences are known and what biological context they carry.

## Top ESMC SAE features
- Low-complexity flexible segments: 0.68 (regions: 2-214 peak 116, 222-333 peak 288)
- Transmembrane and low-complexity helices: 0.57 (regions: 211-227 peak 216, 160-180 peak 169, 39-67 peak 50, 259-284 peak 271, 133-150 peak 146, 7-16 peak 12, 306-311 peak 307, 116-116 peak 116)
- Tryptophan residue detector: 0.55 (regions: 100-100 peak 100, 3-3 peak 3, 317-317 peak 317, 84-84 peak 84, 190-190 peak 190)
- Hydrophobic alpha-helical signal/anchor motif: 0.54 (regions: 263-266 peak 266, 51-54 peak 52, 201-201 peak 201, 167-174 peak 169, 74-83 peak 76, 40-41 peak 40, 138-147 peak 145, 217-226 peak 222, 11-11 peak 11, 211-211 peak 211)
- Alpha-helix caps and kinks: 0.54 (regions: 266-276 peak 270, 176-176 peak 176, 162-169 peak 165, 56-57 peak 57, 80-82 peak 80, 2-16 peak 11, 47-51 peak 47, 40-40 peak 40, 205-222 peak 222, 62-65 peak 62)
- Low-complexity disordered segments: 0.53 (regions: 244-244 peak 244, 94-110 peak 99, 2-8 peak 4, 331-332 peak 331, 251-253 peak 253, 232-238 peak 235, 67-89 peak 82, 181-181 peak 181, 295-300 peak 296, 187-209 peak 201)
- Disordered juxtamembrane C-terminal tails: 0.53 (regions: 298-332 peak 331, 180-181 peak 180, 3-6 peak 5, 190-190 peak 190, 143-143 peak 143)
- Signal peptides and coiled-coils: 0.50 (regions: 211-214 peak 214, 7-8 peak 8, 159-166 peak 163, 41-48 peak 48, 59-66 peak 59, 140-148 peak 144, 296-300 peak 300, 233-237 peak 233, 34-34 peak 34, 88-90 peak 90)
- Cysteine-centered motif signal: 0.49 (regions: 190-190 peak 190, 320-320 peak 320, 300-300 peak 300, 23-23 peak 23, 122-122 peak 122, 247-247 peak 247, 257-257 peak 257, 152-156 peak 156, 32-32 peak 32, 100-100 peak 100)
- Ser/Thr/Arg-rich targeting leaders: 0.45 (regions: 78-78 peak 78, 3-4 peak 3, 227-240 peak 238, 316-333 peak 318, 86-116 peak 88, 285-302 peak 301, 183-198 peak 198, 247-256 peak 250, 154-154 peak 154, 308-311 peak 311)
