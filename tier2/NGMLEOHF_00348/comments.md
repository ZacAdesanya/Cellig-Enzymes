# NGMLEOHF_00348 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 228 aa | Atlas hash: 9c9f4f1aaedffcc37a2dac26683e6f78

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.115 |
| Mean pLDDT | 0.394 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
The structure was predicted using ESMFold2 with very low confidence (pTM 0.11, mean pLDDT 0.39), indicating the sequence is likely largely disordered rather than stably folded — this aligns well with what the [ESMC](https://biohub.ai/models/esmc) SAE features show. All top features (values 0.52–0.86, moderate reliability) converge on a consistent picture: the sequence is dominated by intrinsically disordered, low-complexity regions enriched in Ser, Thr, Arg, and Gly, with scattered polybasic patches and short amphipathic helical segments distributed across its length.

The strongest feature ("Ser/Thr/Arg-rich targeting leaders") fires broadly across much of the sequence, with the highest activation near the N-terminus (residues 2–18 and 24–66) — consistent with a targeting or transit peptide-like character. The protein is not currently in the Atlas (no cluster membership data available).

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or can you share more context about where this sequence comes from?

## Top ESMC SAE features
- Ser/Thr/Arg-rich targeting leaders: 0.86 (regions: 2-18 peak 3, 24-66 peak 32, 165-182 peak 177, 204-219 peak 209, 90-125 peak 108, 135-142 peak 141, 226-226 peak 226, 196-198 peak 196, 187-187 peak 187, 71-72 peak 72)
- Sparse mid-protein residue activations: 0.78 (regions: 191-191 peak 191, 125-134 peak 130, 57-57 peak 57, 71-76 peak 76, 204-204 peak 204, 46-47 peak 47, 16-16 peak 16, 185-185 peak 185, 6-8 peak 8, 83-86 peak 86)
- Short disordered amphipathic helices: 0.73 (regions: 1-13 peak 11, 60-63 peak 62, 18-23 peak 21, 107-115 peak 107, 33-51 peak 50, 89-100 peak 100, 212-227 peak 214, 170-170 peak 170, 143-143 peak 143, 192-207 peak 205)
- Alpha-helix caps and kinks: 0.61 (regions: 75-78 peak 76, 132-135 peak 134, 48-48 peak 48, 14-16 peak 14, 54-59 peak 54, 157-157 peak 157, 127-127 peak 127, 3-7 peak 7, 118-118 peak 118, 96-106 peak 99)
- Disordered juxtamembrane C-terminal tails: 0.61 (regions: 198-227 peak 224, 189-190 peak 189, 6-6 peak 6, 82-82 peak 82)
- Polybasic disordered loop motifs: 0.61 (regions: 2-2 peak 2, 215-215 peak 215, 57-64 peak 61, 13-52 peak 35, 103-106 peak 106, 176-176 peak 176, 153-158 peak 154, 113-120 peak 115, 81-82 peak 81, 7-8 peak 8)
- Ser/Thr/Gly-rich IDRs: 0.60 (regions: 51-51 peak 51, 3-4 peak 3, 45-46 peak 45, 25-32 peak 25, 10-17 peak 17, 128-128 peak 128, 175-177 peak 177, 90-93 peak 93, 209-211 peak 209, 98-113 peak 101)
- Signal peptides and coiled-coils: 0.54 (regions: 39-39 peak 39, 52-67 peak 56, 185-185 peak 185, 205-221 peak 214, 1-8 peak 4, 24-34 peak 26, 105-119 peak 119, 133-146 peak 142, 165-179 peak 175, 82-100 peak 86)
- Hydrophobic alpha-helical signal/anchor motif: 0.53 (regions: 67-67 peak 67, 127-133 peak 130, 155-161 peak 155, 49-49 peak 49, 166-166 peak 166, 177-182 peak 178, 10-23 peak 23, 223-226 peak 223, 28-36 peak 36, 94-94 peak 94)
- Low-complexity flexible segments: 0.52 (regions: 16-228 peak 95, 2-2 peak 2)
